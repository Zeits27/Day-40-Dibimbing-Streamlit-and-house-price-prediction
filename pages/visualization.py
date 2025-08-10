# pages/visualization.py
import streamlit as st
import pandas as pd
import joblib
import os
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import numpy as np
from pipeline import HousingPricePipeline  # 🔹 tambahan

MODEL_DIR = "models"

def show():
    st.header("📊 Visualisasi Data & Performa Model")
    st.write("Gunakan halaman ini untuk melihat distribusi fitur, korelasi, dan performa model pada dataset (upload atau pakai demo).")

    # Pilih dataset: demo atau upload
    use_demo = st.checkbox("Gunakan dataset demo (train.csv)", value=True)

    if use_demo:
        if not os.path.exists("train.csv"):
            st.error("train.csv tidak ditemukan di root proyek.")
            return
        df = pd.read_csv("train.csv")
    else:
        uploaded = st.file_uploader("Upload CSV untuk visualisasi (boleh berisi kolom target)", type=["csv"])
        if uploaded is None:
            st.info("Upload file CSV atau centang 'Gunakan dataset demo'.")
            return
        df = pd.read_csv(uploaded)

    st.subheader("Preview dataset")
    st.dataframe(df.head())

    # Distribusi fitur numerik
    num_cols = df.select_dtypes(include=["int64","float64"]).columns.tolist()
    if num_cols:
        st.subheader("Distribusi Fitur Numerik")
        col = st.selectbox("Pilih kolom numerik", num_cols)
        fig, ax = plt.subplots()
        sns.histplot(df[col].dropna(), kde=True, ax=ax)
        ax.set_title(f"Distribusi {col}")
        st.pyplot(fig)
    else:
        st.info("Tidak ada kolom numerik untuk divisualisasikan.")

    # Heatmap korelasi
    if len(num_cols) >= 2:
        st.subheader("Heatmap Korelasi (numerik)")
        fig, ax = plt.subplots(figsize=(8,6))
        sns.heatmap(df[num_cols].corr(), annot=True, cmap="coolwarm", ax=ax)
        st.pyplot(fig)
    else:
        st.info("Butuh minimal 2 kolom numerik untuk korelasi.")

    # ===== Evaluasi Model =====
    if os.path.exists(MODEL_DIR):
        try:
            # Load pipeline & model
            pipeline = HousingPricePipeline()
            pipeline.load_model(
                model_path=os.path.join(MODEL_DIR, "housing_model.joblib"),
                preprocessor_path=os.path.join(MODEL_DIR, "housing_preprocessor.joblib"),
                encoders_path=os.path.join(MODEL_DIR, "housing_encoders.joblib"),
                metadata_path=os.path.join(MODEL_DIR, "housing_metadata.joblib"),
            )
            target_col = pipeline.target_column
            st.write(f"Model ditemukan di `{MODEL_DIR}` (target_col = {target_col})")
        except Exception as e:
            st.warning(f"Gagal load model metadata: {e}")
            pipeline = None
            target_col = None
    else:
        st.info("Model belum disimpan (folder `models/` tidak ada). Jalankan training dulu.")
        pipeline = None
        target_col = None

    # Evaluasi model jika target tersedia
    if pipeline is not None and target_col in df.columns:
        st.subheader("Evaluasi model pada dataset")

        # 🔹 Isi NaN seperti saat training
        numeric_cols = df.select_dtypes(include=["number"]).columns
        df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())
        categorical_cols = df.select_dtypes(include=["object"]).columns
        df[categorical_cols] = df[categorical_cols].fillna("Unknown")

        # 🔹 Preprocessing untuk bikin kolom tambahan & encoding kategorikal
        processed_df = pipeline.preprocess_data(df)

        # 🔹 Pastikan semua kolom fitur ada
        missing = [c for c in pipeline.feature_columns if c not in processed_df.columns]
        if missing:
            st.info(f"Ada kolom fitur yang diisi default karena tidak ada di dataset: {missing}")
            for c in missing:
                processed_df[c] = 0

        # 🔹 Susun X sesuai urutan fitur training
        X = processed_df[pipeline.feature_columns]
        y = df[target_col]

        # 🔹 Scaling jika model LinearRegression
        if pipeline.best_model_name == 'LinearRegression' and pipeline.preprocessor is not None:
            X = pipeline.preprocessor.transform(X)

        try:
            preds = pipeline.model.predict(X)

            # Perbaikan: hitung RMSE tanpa arg 'squared' agar kompatibel dengan semua versi sklearn
            mse = mean_squared_error(y, preds)
            rmse = np.sqrt(mse)

            mae = mean_absolute_error(y, preds)
            r2 = r2_score(y, preds)
            st.metric("RMSE", f"{rmse:.2f}")
            st.metric("MAE", f"{mae:.2f}")
            st.metric("R²", f"{r2:.3f}")

            # Plot Actual vs Predicted
            fig, ax = plt.subplots()
            ax.scatter(y, preds, alpha=0.6)
            ax.plot([y.min(), y.max()], [y.min(), y.max()], 'r--')
            ax.set_xlabel("Actual")
            ax.set_ylabel("Predicted")
            ax.set_title("Actual vs Predicted")
            st.pyplot(fig)
        except Exception as e:
            st.error(f"Gagal evaluasi model: {e}")
