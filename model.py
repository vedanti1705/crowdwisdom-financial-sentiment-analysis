from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, classification_report
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FEATURES = ["return_lag1", "return_lag2", "sentiment_lag1", "sentiment_count", "positive_share", "negative_share"]

def train_model(data):
    if len(data) < 30:
        raise ValueError("At least 30 usable daily rows are recommended for this baseline model.")
    X, y = data[FEATURES], data["target_up"]
    split = int(len(data) * 0.8)
    if split < 10 or len(data) - split < 5:
        raise ValueError("Not enough rows for a chronological train/test split.")
    model = make_pipeline(
        SimpleImputer(strategy="median"),
        StandardScaler(),
        RandomForestClassifier(n_estimators=150, max_depth=4, random_state=42, class_weight="balanced")
    )
    model.fit(X.iloc[:split], y.iloc[:split])
    prediction = model.predict(X.iloc[split:])
    metrics = {
        "accuracy": accuracy_score(y.iloc[split:], prediction),
        "report": classification_report(y.iloc[split:], prediction, zero_division=0),
        "test_rows": len(y.iloc[split:])
    }
    return model, metrics

def estimate_direction(model, data):
    probability_up = float(model.predict_proba(data[FEATURES].tail(1))[0][1])
    return {"direction": "UP" if probability_up >= 0.5 else "DOWN", "probability_up": probability_up}
