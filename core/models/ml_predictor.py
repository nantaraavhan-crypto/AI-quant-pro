from pathlib import Path
import joblib


def get_latest_model_path():
    models = sorted(Path("models").glob("best_model_*.pkl"))
    return models[-1] if models else None


def predict_probability(df):
    model_path = get_latest_model_path()

    if model_path is None:
        return 50.0

    try:
        model = joblib.load(model_path)

        non_features = {
            "Open", "High", "Low", "Close", "Volume",
            "Symbol", "Target", "Future_Return"
        }

        feature_cols = [c for c in df.columns if c not in non_features]
        latest = df[feature_cols].iloc[[-1]]

        probability = model.predict_proba(latest)[0][1]
        return round(probability * 100, 2)

    except Exception:
        return 50.0