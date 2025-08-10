# pages/predict.py
import streamlit as st
import pandas as pd
import joblib
import os
from pipeline import HousingPricePipeline

MODEL_DIR = "models"

def show():
    st.header("🔮 Prediksi Harga Rumah")
    st.write("Upload CSV berisi fitur mentah (tanpa kolom target). Kolom tambahan akan dihitung otomatis.")

    @st.cache_resource
    def load_pipeline():
        if not os.path.exists(MODEL_DIR):
            raise FileNotFoundError("Folder 'models/' tidak ditemukan. Jalankan training dulu.")
        
        pipeline = HousingPricePipeline()
        pipeline.load_model(
            model_path=os.path.join(MODEL_DIR, "housing_model.joblib"),
            preprocessor_path=os.path.join(MODEL_DIR, "housing_preprocessor.joblib"),
            encoders_path=os.path.join(MODEL_DIR, "housing_encoders.joblib"),
            metadata_path=os.path.join(MODEL_DIR, "housing_metadata.joblib"),
        )
        return pipeline

    try:
        pipeline = load_pipeline()
    except Exception as e:
        st.error(f"Gagal memuat model: {e}")
        return

    uploaded = st.file_uploader("Upload file CSV untuk prediksi", type=["csv"])
    if uploaded is None:
        st.info("Silakan upload file CSV berisi fitur input mentah.")
        return

    try:
        df_in = pd.read_csv(uploaded)
    except Exception as e:
        st.error(f"Gagal membaca CSV: {e}")
        return

    st.subheader("Preview input")
    st.dataframe(df_in.head())

    # ======== Isi missing value dulu (mirip load_data) ========
    numeric_cols = df_in.select_dtypes(include=["number"]).columns
    df_in[numeric_cols] = df_in[numeric_cols].fillna(df_in[numeric_cols].median())

    categorical_cols = df_in.select_dtypes(include=["object"]).columns
    df_in[categorical_cols] = df_in[categorical_cols].fillna("Unknown")
    # =========================================================

    # ======== Preprocessing untuk buat kolom tambahan ========
    processed_df = pipeline.preprocess_data(df_in)
    # =========================================================

    # ======== Validasi kolom setelah preprocessing ===========
    missing = [c for c in pipeline.feature_columns if c not in processed_df.columns]
    if missing:
        st.error(f"Data masih kurang kolom: {missing}")
        return
    # =========================================================

    if st.button("🔮 Jalankan Prediksi"):
        try:
            X = processed_df[pipeline.feature_columns].copy()

            # Scale jika model LinearRegression
            if pipeline.best_model_name == 'LinearRegression' and pipeline.preprocessor is not None:
                X = pipeline.preprocessor.transform(X)

            preds = pipeline.model.predict(X)
            df_out = df_in.copy()
            df_out["PredictedSalePrice"] = preds

            st.success("Prediksi selesai.")
            st.dataframe(df_out)

            csv = df_out.to_csv(index=False).encode("utf-8")
            st.download_button("💾 Download Hasil Prediksi", data=csv, file_name="predictions.csv", mime="text/csv")
        except Exception as e:
            st.error(f"Gagal melakukan prediksi: {e}")
