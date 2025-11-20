import joblib
def test_models_load():
    joblib.load(r"/mnt/data/cybersecurity-threat-analysis/models/isolation_forest_model.pkl")
    joblib.load(r"/mnt/data/cybersecurity-threat-analysis/models/random_forest_classifier.pkl")
    joblib.load(r"/mnt/data/cybersecurity-threat-analysis/models/scaler.pkl")
