import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score, learning_curve
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

class HousingPricePipeline:
    def __init__(self):
        self.preprocessor = None
        self.model = None
        self.label_encoders = {}
        self.feature_columns = None
        self.target_column = 'SalePrice'
        
    def load_data(self, file_path):
        """Load and basic preprocessing of data"""
        df = pd.read_csv(file_path)
        
        # Handle missing values for numeric columns
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())
        
        # Handle missing values for categorical columns
        categorical_cols = df.select_dtypes(include=['object']).columns
        df[categorical_cols] = df[categorical_cols].fillna('Unknown')
        
        return df
    
    def preprocess_data(self, df):
        """Preprocess the data"""
        # Create copy
        data = df.copy()
        
        # Drop Id column if it exists
        if 'Id' in data.columns:
            data = data.drop('Id', axis=1)
        
        # Create new features
        data['TotalSF'] = data['1stFlrSF'] + data['2ndFlrSF'] + data['TotalBsmtSF']
        data['HouseAge'] = data['YrSold'] - data['YearBuilt']
        data['YearsSinceRemod'] = data['YrSold'] - data['YearRemodAdd']
        data['TotalBathrooms'] = data['FullBath'] + data['HalfBath'] + data['BsmtFullBath'] + data['BsmtHalfBath']
        
        # Encode categorical variables
        categorical_columns = data.select_dtypes(include=['object']).columns.tolist()
        if self.target_column in categorical_columns:
            categorical_columns.remove(self.target_column)
        
        for col in categorical_columns:
            if col in data.columns:
                if col not in self.label_encoders:
                    self.label_encoders[col] = LabelEncoder()
                    data[col] = self.label_encoders[col].fit_transform(data[col].astype(str))
                else:
                    try:
                        data[col] = self.label_encoders[col].transform(data[col].astype(str))
                    except ValueError:
                        # Handle unseen labels
                        unique_labels = self.label_encoders[col].classes_
                        data[col] = data[col].astype(str).apply(lambda x: x if x in unique_labels else unique_labels[0])
                        data[col] = self.label_encoders[col].transform(data[col])
        
        return data
    
    def train_models(self, df):
        """Train multiple models and select the best one"""
        # Preprocess data
        data = self.preprocess_data(df)
        
        # Prepare features and target
        if self.target_column not in data.columns:
            raise ValueError(f"Target column '{self.target_column}' not found in data")
        
        X = data.drop(self.target_column, axis=1)
        y = data[self.target_column]
        self.feature_columns = X.columns.tolist()
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, 
                                                          random_state=42)
        
        # Scale features
        self.preprocessor = StandardScaler()
        X_train_scaled = self.preprocessor.fit_transform(X_train)
        X_test_scaled = self.preprocessor.transform(X_test)
        
        # Models to try
        models = {
            'RandomForest': RandomForestRegressor(n_estimators=100, random_state=42),
            'GradientBoosting': GradientBoostingRegressor(random_state=42),
            'LinearRegression': LinearRegression()
        }
        
        best_score = float('-inf')
        best_model_name = None
        model_scores = {}
        
        print("Training models...")
        for name, model in models.items():
            # Cross validation
            if name == 'LinearRegression':
                scores = cross_val_score(model, X_train_scaled, y_train, cv=5, scoring='r2')
                model.fit(X_train_scaled, y_train)
                y_pred = model.predict(X_test_scaled)
            else:
                scores = cross_val_score(model, X_train, y_train, cv=5, scoring='r2')
                model.fit(X_train, y_train)
                y_pred = model.predict(X_test)
            
            # Calculate metrics
            r2 = r2_score(y_test, y_pred)
            rmse = np.sqrt(mean_squared_error(y_test, y_pred))
            mae = mean_absolute_error(y_test, y_pred)
            
            model_scores[name] = {
                'cv_mean': scores.mean(),
                'cv_std': scores.std(),
                'r2_score': r2,
                'rmse': rmse,
                'mae': mae,
                'model': model
            }
            
            print(f"{name}: CV R² = {scores.mean():.4f} (+/- {scores.std() * 2:.4f}), Test R² = {r2:.4f}, RMSE = {rmse:.2f}")
            
            if r2 > best_score:
                best_score = r2
                best_model_name = name
        
        # Select best model
        self.model = model_scores[best_model_name]['model']
        print(f"\nBest model: {best_model_name} with R² score: {best_score:.4f}")
        
        # Store results for later use
        self.model_scores = model_scores
        self.X_test = X_test_scaled if best_model_name == 'LinearRegression' else X_test
        self.y_test = y_test
        self.best_model_name = best_model_name
        
        return model_scores
    
    def evaluate_model(self):
        """Evaluate the best model"""
        if self.model is None:
            raise ValueError("Model not trained yet!")
        
        # Predictions
        y_pred = self.model.predict(self.X_test)
        
        # Calculate metrics
        r2 = r2_score(self.y_test, y_pred)
        rmse = np.sqrt(mean_squared_error(self.y_test, y_pred))
        mae = mean_absolute_error(self.y_test, y_pred)
        
        print(f"Model Evaluation:")
        print(f"R² Score: {r2:.4f}")
        print(f"RMSE: {rmse:.2f}")
        print(f"MAE: {mae:.2f}")
        
        return {
            'r2_score': r2,
            'rmse': rmse,
            'mae': mae,
            'y_true': self.y_test,
            'y_pred': y_pred
        }
    
    def get_learning_curve(self, df, cv=5):
        """Generate learning curve data"""
        if self.model is None:
            raise ValueError("Model not trained yet!")
        
        data = self.preprocess_data(df)
        X = data.drop(self.target_column, axis=1)[self.feature_columns]
        y = data[self.target_column]
        
        if self.best_model_name == 'LinearRegression':
            X = self.preprocessor.transform(X)
        
        train_sizes, train_scores, val_scores = learning_curve(
            self.model, X, y, cv=cv, n_jobs=-1, 
            train_sizes=np.linspace(0.1, 1.0, 10),
            scoring='r2'
        )
        
        return train_sizes, train_scores, val_scores
    
    def predict(self, data):
        """Make predictions on new data"""
        if self.model is None:
            raise ValueError("Model not trained yet!")
        
        # Preprocess data
        processed_data = self.preprocess_data(data)
        
        # Ensure same columns as training
        for col in self.feature_columns:
            if col not in processed_data.columns:
                processed_data[col] = 0
        
        processed_data = processed_data[self.feature_columns]
        
        # Scale if needed
        if self.best_model_name == 'LinearRegression':
            processed_data = self.preprocessor.transform(processed_data)
        
        # Predict
        predictions = self.model.predict(processed_data)
        
        return predictions
    
    def get_feature_importance(self):
        """Get feature importance for tree-based models"""
        if self.model is None:
            raise ValueError("Model not trained yet!")
        
        if hasattr(self.model, 'feature_importances_'):
            importance_df = pd.DataFrame({
                'feature': self.feature_columns,
                'importance': self.model.feature_importances_
            }).sort_values('importance', ascending=False)
            return importance_df
        else:
            return None
    
    def save_model(self, model_path='housing_model.joblib', preprocessor_path='housing_preprocessor.joblib', 
                   encoders_path='housing_encoders.joblib'):
        """Save trained model and preprocessors"""
        joblib.dump(self.model, model_path)
        if self.preprocessor is not None:
            joblib.dump(self.preprocessor, preprocessor_path)
        joblib.dump(self.label_encoders, encoders_path)
        joblib.dump({
            'feature_columns': self.feature_columns,
            'best_model_name': self.best_model_name,
            'target_column': self.target_column
        }, 'housing_metadata.joblib')
        print(f"Model saved to {model_path}")
    
    def load_model(self, model_path='housing_model.joblib', preprocessor_path='housing_preprocessor.joblib',
                   encoders_path='housing_encoders.joblib', metadata_path='housing_metadata.joblib'):
        """Load trained model and preprocessors"""
        self.model = joblib.load(model_path)
        try:
            self.preprocessor = joblib.load(preprocessor_path)
        except:
            self.preprocessor = None
        self.label_encoders = joblib.load(encoders_path)
        metadata = joblib.load(metadata_path)
        self.feature_columns = metadata['feature_columns']
        self.best_model_name = metadata['best_model_name']
        self.target_column = metadata['target_column']
        print(f"Model loaded from {model_path}")

def main():
    """Main training function"""
    # Initialize pipeline
    pipeline = HousingPricePipeline()
    
    # Load data
    df = pipeline.load_data('train.csv')  # Replace with your data path
    print(f"Data loaded: {df.shape}")
    
    # Train models
    model_scores = pipeline.train_models(df)
    
    # Evaluate best model
    evaluation = pipeline.evaluate_model()
    
    # Save model
    pipeline.save_model()
    
    print("\nTraining completed!")
    return pipeline, evaluation

if __name__ == "__main__":
    pipeline, evaluation = main()