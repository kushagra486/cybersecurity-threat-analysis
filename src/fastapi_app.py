from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI(title="Web Threat Prediction API")

class Sample(BaseModel):
    bytes_in: float
    bytes_out: float
    duration_seconds: float = 600.0

# Load models once
iso = joblib.load("/mnt/data/cybersecurity-threat-analysis/models/isolation_forest_model.pkl")
rf = joblib.load("/mnt/data/cybersecurity-threat-analysis/models/random_forest_classifier.pkl")
scaler = joblib.load("/mnt/data/cybersecurity-threat-analysis/models/scaler.pkl")

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/predict")
def predict(sample: Sample):
    df = pd.DataFrame([sample.dict()])
    df['total_bytes'] = df['bytes_in'] + df['bytes_out']
    df['avg_packet_size'] = df['total_bytes'] / df['duration_seconds'] if df['duration_seconds'].iloc[0] != 0 else 0.0
    features = ['bytes_in','bytes_out','duration_seconds','avg_packet_size']
    X = df[features].astype(float)
    # Anomaly
    anomaly = iso.predict(X)[0]
    anomaly_label = 'anomaly' if anomaly == -1 else 'normal'
    # Classification
    X_scaled = scaler.transform(X)
    cls = rf.predict(X_scaled)[0]
    cls_label = 'suspicious' if cls == 1 else 'normal'
    return {"anomaly": anomaly_label, "classification": cls_label}

@app.post("/predict_batch")
def predict_batch(samples: list[Sample]):
    import pandas as pd
    df = pd.DataFrame([s.dict() for s in samples])
    df['total_bytes'] = df['bytes_in'] + df['bytes_out']
    df['avg_packet_size'] = df['total_bytes'] / df['duration_seconds'].replace(0, 1)
    features = ['bytes_in','bytes_out','duration_seconds','avg_packet_size']
    X = df[features].astype(float)
    anomalies = iso.predict(X).tolist()
    anomalies = ['anomaly' if a == -1 else 'normal' for a in anomalies]
    X_scaled = scaler.transform(X)
    cls = rf.predict(X_scaled).tolist()
    cls = ['suspicious' if c == 1 else 'normal' for c in cls]
    return {'anomalies': anomalies, 'classifications': cls}