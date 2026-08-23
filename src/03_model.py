"""Logistic regression: which subscriber attributes drive churn?"""
import json
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "tables"
CATEGORICAL = ["plan_type", "contract_type"]
NUMERIC = ["tenure_months", "monthly_charges", "data_usage_gb", "num_complaints"]


def main():
    df = pd.read_csv(ROOT / "data" / "raw" / "subscribers.csv")
    X = df[CATEGORICAL + NUMERIC]
    y = df["churned"]
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

    pre = ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL),
        ("num", StandardScaler(), NUMERIC),
    ])
    clf = Pipeline([("prep", pre), ("model", LogisticRegression(max_iter=1000))])
    clf.fit(X_tr, y_tr)
    pred = clf.predict(X_te)
    proba = clf.predict_proba(X_te)[:, 1]

    metrics = {
        "accuracy": round(accuracy_score(y_te, pred), 4),
        "f1_score": round(f1_score(y_te, pred), 4),
        "roc_auc": round(roc_auc_score(y_te, proba), 4),
        "baseline_churn_rate": round(y.mean(), 4),
    }
    print(metrics)

    ohe_names = clf.named_steps["prep"].named_transformers_["cat"].get_feature_names_out(CATEGORICAL)
    names = list(ohe_names) + NUMERIC
    coefs = clf.named_steps["model"].coef_[0]
    imp = (pd.DataFrame({"feature": names, "coefficient": coefs})
           .assign(abs_coef=lambda d: d["coefficient"].abs())
           .sort_values("abs_coef", ascending=False).drop(columns="abs_coef"))
    imp["coefficient"] = imp["coefficient"].round(3)
    imp.to_csv(OUT / "model_top_drivers.csv", index=False)
    print(imp.to_string(index=False))
    (OUT / "model_metrics.json").write_text(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
