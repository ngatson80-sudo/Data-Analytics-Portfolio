"""Telco Customer Churn — XGBoost training and batch prediction.

Place WA_Fn-UseC_-Telco-Customer-Churn.csv beside this script, or pass --data.
"""
import argparse
import pickle
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import (
    accuracy_score, classification_report, ConfusionMatrixDisplay,
    confusion_matrix, f1_score, precision_score, recall_score, roc_auc_score,
    RocCurveDisplay,
)
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, MinMaxScaler
from xgboost import XGBClassifier
from imblearn.over_sampling import RandomOverSampler


def prepare_data(csv_path: Path):
    df = pd.read_csv(csv_path)
    df.drop(columns=["customerID"], errors="ignore", inplace=True)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df.dropna(subset=["TotalCharges"], inplace=True)
    df.drop_duplicates(inplace=True)
    df.reset_index(drop=True, inplace=True)

    df = pd.get_dummies(
        df, columns=["Contract", "PaymentMethod"], drop_first=True
    )
    df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})
    for col in df.select_dtypes(include="object").columns:
        df[col] = LabelEncoder().fit_transform(df[col].astype(str))

    X = df.drop(columns=["Churn"])
    y = df["Churn"].astype(int)
    return train_test_split(
        X, y, test_size=0.2, random_state=100, stratify=y
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--data",
        default="WA_Fn-UseC_-Telco-Customer-Churn.csv",
        help="Path to the Telco Customer Churn CSV",
    )
    args = parser.parse_args()
    data_path = Path(args.data)
    if not data_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {data_path}. Download the CSV and pass --data."
        )

    X_train, X_test, y_train, y_test = prepare_data(data_path)
    scaler = MinMaxScaler()
    X_train_sc = pd.DataFrame(
        scaler.fit_transform(X_train), columns=X_train.columns, index=X_train.index
    )
    X_test_sc = pd.DataFrame(
        scaler.transform(X_test), columns=X_test.columns, index=X_test.index
    )

    sampler = RandomOverSampler(random_state=100)
    X_resampled, y_resampled = sampler.fit_resample(X_train_sc, y_train)

    model = XGBClassifier(
        random_state=42, colsample_bytree=0.3, gamma=0.2,
        learning_rate=0.15, max_depth=3, min_child_weight=1,
        n_estimators=1000, eval_metric="logloss", verbosity=0,
    )
    model.fit(X_resampled, y_resampled)

    y_pred = model.predict(X_test_sc)
    y_prob = model.predict_proba(X_test_sc)[:, 1]
    print("XGBoost — test set")
    print(f"Accuracy : {accuracy_score(y_test, y_pred):.4f}")
    print(f"F1-score : {f1_score(y_test, y_pred):.4f}")
    print(f"Precision: {precision_score(y_test, y_pred):.4f}")
    print(f"Recall   : {recall_score(y_test, y_pred):.4f}")
    print(f"ROC-AUC  : {roc_auc_score(y_test, y_prob):.4f}")
    print(classification_report(y_test, y_pred, target_names=["No Churn", "Churn"]))

    ConfusionMatrixDisplay(
        confusion_matrix(y_test, y_pred), display_labels=["No Churn", "Churn"]
    ).plot()
    plt.tight_layout()
    plt.savefig("confusion_matrix.png", dpi=150)
    RocCurveDisplay.from_predictions(y_test, y_prob)
    plt.tight_layout()
    plt.savefig("roc_curve.png", dpi=150)

    bundle = {"model": model, "scaler": scaler, "features": list(X_train.columns)}
    with open("xgboost_churn_model.pkl", "wb") as f:
        pickle.dump(bundle, f)
    print("Saved: xgboost_churn_model.pkl, confusion_matrix.png, roc_curve.png")


if __name__ == "__main__":
    main()
