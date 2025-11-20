import streamlit as st
import pandas as pd
import joblib
import numpy as np

st.set_page_config(page_title="Web Threat Detector", layout="wide")

st.title("Web Threat Detector — Streamlit Dashboard")

st.markdown("Upload a CSV or use a sample to predict anomalies and classifications using pre-trained models.")

@st.cache_resource
def load_models():
    iso = joblib.load("/mnt/data/cybersecurity-threat-analysis/models/isolation_forest_model.pkl")
    rf = joblib.load("/mnt/data/cybersecurity-threat-analysis/models/random_forest_classifier.pkl")
    scaler = joblib.load("/mnt/data/cybersecurity-threat-analysis/models/scaler.pkl")
    return iso, rf, scaler

iso, rf, scaler = load_models()

uploaded = st.file_uploader('Upload CSV file with columns: bytes_in, bytes_out, creation_time (optional)', type=['csv'])
if uploaded is not None:
    df = pd.read_csv(uploaded)
else:
    if st.button("Use sample from project dataset"):
        df = pd.read_csv(r"/mnt/data/CloudWatch_Traffic_Web_Attack.csv")
    else:
        st.info("Upload a CSV or click the sample button to load example data.")
        st.stop()

# Basic feature engineering
df['duration_seconds'] = df.get('duration_seconds', 600)
df['total_bytes'] = df['bytes_in'] + df['bytes_out']
df['avg_packet_size'] = df['total_bytes'] / df['duration_seconds'].replace(0, pd.NA)
df['avg_packet_size'] = df['avg_packet_size'].fillna(0)

features = ['bytes_in','bytes_out','duration_seconds','avg_packet_size']
X = df[features].fillna(0).astype(float)

# Anomaly prediction
df['anomaly'] = iso.predict(X)
df['anomaly_label'] = df['anomaly'].map({1:'normal', -1:'anomaly'})

# Classification prediction
X_scaled = scaler.transform(X)
df['is_suspicious'] = rf.predict(X_scaled)
df['is_suspicious_label'] = df['is_suspicious'].map({1:'suspicious', 0:'normal'})

st.subheader("Prediction Summary")
st.write(df[['bytes_in','bytes_out','duration_seconds','avg_packet_size','anomaly_label','is_suspicious_label']].head(50))

st.subheader("Counts")
col1, col2 = st.columns(2)
col1.metric("Anomalies", int((df['anomaly']==-1).sum()))
col2.metric("Suspicious (classifier)", int((df['is_suspicious']==1).sum()))

st.subheader("Download Results")
csv = df.to_csv(index=False).encode('utf-8')
st.download_button("Download predictions CSV", csv, file_name="predictions.csv", mime="text/csv")

st.sidebar.header("Sample controls")
st.sidebar.write("Model files:")
st.sidebar.write("- isolation_forest_model.pkl")
st.sidebar.write("- random_forest_classifier.pkl")
st.sidebar.write("- scaler.pkl")

st.info("Tip: For production, run the FastAPI prediction service and point this dashboard to it.")