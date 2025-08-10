# train_pipeline.py
import os
import shutil
import argparse
import joblib
from pipeline import HousingPricePipeline  # gunakan pipeline asli kamu

def main(dataset_path="train.csv", model_dir="models"):
    os.makedirs(model_dir, exist_ok=True)

    print("== Initialize pipeline ==")
    pipeline = HousingPricePipeline()

    print(f"== Loading data from: {dataset_path} ==")
    df = pipeline.load_data(dataset_path)
    print(f" Data shape: {df.shape}")

    print("== Training models (this may take a while) ==")
    model_scores = pipeline.train_models(df)

    print("== Evaluating selected model ==")
    eval_res = pipeline.evaluate_model()

    print("== Saving artifacts to models/ ==")
    model_path = os.path.join(model_dir, "housing_model.joblib")
    pre_path = os.path.join(model_dir, "housing_preprocessor.joblib")
    encoders_path = os.path.join(model_dir, "housing_encoders.joblib")
    meta_path = os.path.join(model_dir, "housing_metadata.joblib")

    # pipeline.save_model writes default files in CWD; call it with our filenames
    pipeline.save_model(model_path=model_path, preprocessor_path=pre_path, encoders_path=encoders_path)

    # move metadata file (save_model wrote housing_metadata.joblib in CWD)
    if os.path.exists("housing_metadata.joblib"):
        shutil.move("housing_metadata.joblib", meta_path)

    print(f"Saved: \n - model: {model_path}\n - preprocessor: {pre_path}\n - encoders: {encoders_path}\n - metadata: {meta_path}")
    print("Done.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train housing pipeline and save artifacts")
    parser.add_argument("--dataset", type=str, default="train.csv", help="Path to training CSV")
    parser.add_argument("--model_dir", type=str, default="models", help="Directory to save model artifacts")
    args = parser.parse_args()
    main(dataset_path=args.dataset, model_dir=args.model_dir)
