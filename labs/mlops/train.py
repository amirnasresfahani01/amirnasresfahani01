"""Fit a synthetic classifier and publish a JSON candidate after a validation gate."""

import json
from pathlib import Path

from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split


def train(path=Path("model.json"), threshold=0.8, track=False):
    x, y = make_classification(
        n_samples=1500,
        n_features=4,
        n_informative=3,
        n_redundant=0,
        class_sep=1.7,
        random_state=42,
    )
    a, b, c, d = train_test_split(x, y, test_size=0.25, stratify=y, random_state=42)
    model = LogisticRegression().fit(a, c)
    auc = float(roc_auc_score(d, model.predict_proba(b)[:, 1]))
    if track:
        import mlflow

        mlflow.set_tracking_uri("sqlite:///runs.db")
        with mlflow.start_run():
            mlflow.log_params({"seed": 42, "gate": threshold, "rows": len(a)})
            mlflow.log_metric("validation_auc", auc)
    if auc < threshold:
        raise ValueError("Validation gate failed")
    record = dict(
        weights=model.coef_[0].tolist(),
        bias=float(model.intercept_[0]),
        auc=auc,
        seed=42,
    )
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(record))
    tmp.replace(path)
    return record


if __name__ == "__main__":
    import sys

    print(train(track="--track" in sys.argv))
