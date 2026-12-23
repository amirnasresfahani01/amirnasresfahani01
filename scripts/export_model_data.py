"""Export chart data for the Titanic and housing reports.

Run inside the matching project checkout, in its baseline environment:
    PYTHONPATH=. python <this file> titanic|housing <output.json>
The script stops if the metrics differ from the published evaluation.
"""
import json
import sys

import pandas as pd
from sklearn.metrics import roc_curve
from sklearn.model_selection import train_test_split


def pipeline(module, estimator):
    return module.make_pipeline(module.ColumnTransformer([
        ("numeric", module.make_pipeline(
            module.SimpleImputer(strategy="median"), module.StandardScaler()), module.NUMERIC),
        ("categorical", module.make_pipeline(
            module.SimpleImputer(strategy="most_frequent"),
            module.OneHotEncoder(handle_unknown="ignore")), module.CATEGORICAL),
    ]), estimator)


def titanic():
    import src.baseline as m
    data = m.load_data()
    result = m.evaluate(data)["logistic_regression"]
    if (result["accuracy"], result["f1"], result["roc_auc"]) != (0.8045, 0.7244, 0.8427):
        raise SystemExit(f"Metrics differ from the published evaluation: {result}")
    x_train, x_test, y_train, y_test = train_test_split(
        data[m.NUMERIC + m.CATEGORICAL], data["survived"],
        test_size=0.2, random_state=42, stratify=data["survived"])
    model = pipeline(m, m.LogisticRegression(max_iter=1000)).fit(x_train, y_train)
    fpr, tpr, _ = roc_curve(y_test, model.predict_proba(x_test)[:, 1])
    return {"confusion": result["confusion_matrix"],
            "roc": [[round(float(a), 4), round(float(b), 4)] for a, b in zip(fpr, tpr)]}


def housing():
    import src.train_model as m
    data = pd.read_csv(m.DEFAULT_DATA)
    result = m.evaluate(data)["ridge"]
    if abs(result["mae"] - 22331.01) > 1:
        raise SystemExit(f"Metrics differ from the published evaluation: {result}")
    x_train, x_test, y_train, y_test = train_test_split(
        data[m.NUMERIC + m.CATEGORICAL], data["SalePrice"], test_size=0.2, random_state=42)
    predicted = pipeline(m, m.Ridge()).fit(x_train, y_train).predict(x_test)
    error = predicted - y_test
    group = pd.qcut(y_test, 4, labels=False)
    return {"points": [[int(a), round(float(b))] for a, b in zip(y_test, predicted)],
            "quarters": [{"low": int(y_test[group == i].min()), "high": int(y_test[group == i].max()),
                          "homes": int((group == i).sum()),
                          "mae": round(float(error[group == i].abs().mean())),
                          "mean_error": round(float(error[group == i].mean()))} for i in range(4)]}


if __name__ == "__main__":
    with open(sys.argv[2], "w", encoding="utf-8") as out:
        json.dump({"titanic": titanic, "housing": housing}[sys.argv[1]](), out)
