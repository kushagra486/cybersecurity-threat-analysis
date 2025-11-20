# Models

This folder contains trained model artifacts used by the project.

**Files**
- `isolation_forest_model.pkl` — IsolationForest for anomaly detection.
- `random_forest_classifier.pkl` — RandomForest classifier for suspicious traffic.
- `scaler.pkl` — StandardScaler for preprocessing.

**How to load**

```python
import joblib
iso = joblib.load('models/isolation_forest_model.pkl')
rf = joblib.load('models/random_forest_classifier.pkl')
scaler = joblib.load('models/scaler.pkl')
```

**Input features expected**: bytes_in, bytes_out, duration_seconds, avg_packet_size

**Dataset used to train**: `/mnt/data/CloudWatch_Traffic_Web_Attack.csv`
