from pathlib import Path
from datetime import datetime

import joblib
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

from xgboost import XGBClassifier
from lightgbm import LGBMClassifier


NON_FEATURE_COLUMNS = {
    "Target",
    "Future_Return",
    "Symbol",
    "Open",
    "High",
    "Low",
    "Close",
    "Volume"
}


def evaluate_model(name, model, X_train, y_train, X_test, y_test):
    model.fit(X_train, y_train)

    preds = model.predict(X_test)

    if hasattr(model, "predict_proba"):
        probs = model.predict_proba(X_test)[:, 1]
    else:
        probs = preds

    return {
        "model": name,
        "accuracy": round(accuracy_score(y_test, preds), 4),
        "precision": round(precision_score(y_test, preds, zero_division=0), 4),
        "recall": round(recall_score(y_test, preds, zero_division=0), 4),
        "f1": round(f1_score(y_test, preds, zero_division=0), 4),
        "roc_auc": round(roc_auc_score(y_test, probs), 4),
        "trained_model": model
    }


def train_research_model(df: pd.DataFrame):
    feature_cols = [
        col for col in df.columns
        if col not in NON_FEATURE_COLUMNS
    ]

    X = df[feature_cols]
    y = df["Target"]

    split = int(len(df) * 0.75)

    X_train = X.iloc[:split]
    y_train = y.iloc[:split]

    X_test = X.iloc[split:]
    y_test = y.iloc[split:]

    models = [
        (
            "LogisticRegression",
            LogisticRegression(max_iter=3000, class_weight="balanced")
        ),
        (
            "RandomForest",
            RandomForestClassifier(
                n_estimators=500,
                max_depth=10,
                min_samples_leaf=8,
                random_state=42,
                class_weight="balanced"
            )
        ),
        (
            "GradientBoosting",
            GradientBoostingClassifier(
                n_estimators=300,
                max_depth=3,
                learning_rate=0.03,
                random_state=42
            )
        ),
        (
            "XGBoost",
            XGBClassifier(
                n_estimators=400,
                max_depth=4,
                learning_rate=0.03,
                subsample=0.85,
                colsample_bytree=0.85,
                eval_metric="logloss",
                random_state=42
            )
        ),
        (
            "LightGBM",
            LGBMClassifier(
                n_estimators=400,
                max_depth=5,
                learning_rate=0.03,
                subsample=0.85,
                colsample_bytree=0.85,
                class_weight="balanced",
                random_state=42
            )
        )
    ]

    results = []

    for name, model in models:
        print(f"Training {name}...")
        result = evaluate_model(name, model, X_train, y_train, X_test, y_test)
        results.append(result)

    results_df = pd.DataFrame([
        {k: v for k, v in r.items() if k != "trained_model"}
        for r in results
    ])

    best_result = sorted(
        results,
        key=lambda r: (r["roc_auc"], r["precision"], r["f1"]),
        reverse=True
    )[0]

    best_model = best_result["trained_model"]

    if hasattr(best_model, "feature_importances_"):
        importance_values = best_model.feature_importances_
    elif hasattr(best_model, "coef_"):
        importance_values = abs(best_model.coef_[0])
    else:
        importance_values = [0] * len(feature_cols)

    importance = pd.DataFrame({
        "Feature": feature_cols,
        "Importance": importance_values
    }).sort_values("Importance", ascending=False)

    Path("models").mkdir(exist_ok=True)
    Path("reports/experiments").mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    model_path = f"models/best_model_{best_result['model']}_{timestamp}.pkl"
    comparison_path = f"reports/experiments/model_comparison_{timestamp}.csv"
    importance_path = f"reports/experiments/feature_importance_{timestamp}.csv"

    joblib.dump(best_model, model_path)
    results_df.to_csv(comparison_path, index=False)
    importance.to_csv(importance_path, index=False)

    summary = {
        "best_model": best_result["model"],
        "accuracy": best_result["accuracy"],
        "precision": best_result["precision"],
        "recall": best_result["recall"],
        "f1": best_result["f1"],
        "roc_auc": best_result["roc_auc"],
        "train_rows": len(X_train),
        "test_rows": len(X_test),
        "positive_rate": round(float(y.mean()), 4),
        "features_used": len(feature_cols)
    }

    return summary, importance, model_path, comparison_path, importance_path