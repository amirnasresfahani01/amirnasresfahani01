# Amir Nasr Esfahani

**Applied Machine Learning · Data Science · Data Engineering**

I build Python projects focused on reproducible analysis, reliable data pipelines, and transparent model evaluation. My research interests include digital mental health, wearable sensing, and time-series analysis.

## Featured research

### [Mental Health & Activity Data Analysis](https://github.com/amirnasresfahani01/mental-health-activity-analysis)

A research prototype for minute-level wrist actigraphy, with streaming CSV validation, recording coverage checks, and participant-level aggregation.

- [Exploratory Depresjon aggregate report](https://github.com/amirnasresfahani01/mental-health-activity-analysis/blob/main/docs/depresjon-aggregate-report.md)
- [Synthetic example and setup](https://github.com/amirnasresfahani01/mental-health-activity-analysis#run-the-synthetic-prototype)
- [Automated tests](https://github.com/amirnasresfahani01/mental-health-activity-analysis/tree/main/tests) · [CI runs](https://github.com/amirnasresfahani01/mental-health-activity-analysis/actions)

Public examples use synthetic recordings. Exploratory group comparisons are not clinical diagnostic or causal findings.

## Selected engineering and machine learning projects

| Project | Focus | Reproducible entry point |
| --- | --- | --- |
| [E-Commerce Customer Analytics](https://github.com/amirnasresfahani01/ecommerce-customer-analytics) | Transaction validation, revenue aggregation, RFM segmentation, Spark parity | [Retail pipeline](https://github.com/amirnasresfahani01/ecommerce-customer-analytics#run-the-retail-pipeline) |
| [House Price Prediction](https://github.com/amirnasresfahani01/house-price-prediction) | Regression, preprocessing, held-out evaluation | [Regression baseline](https://github.com/amirnasresfahani01/house-price-prediction#run-the-regression-baseline) |
| [Titanic Survival Prediction](https://github.com/amirnasresfahani01/titanic-ml-project) | Classification, feature engineering, baseline comparison | [Classification baseline](https://github.com/amirnasresfahani01/titanic-ml-project#run-the-classification-baseline) |
| [Local File Indexing and Search](https://github.com/amirnasresfahani01/local-file-indexing-and-search-engine) | Local search, HTML extraction, SQLite and MySQL | [Standalone search](https://github.com/amirnasresfahani01/local-file-indexing-and-search-engine#run-the-standalone-search) |

## Visual results and verified evaluations

| Project | Evidence and analysis |
| --- | --- |
| E-commerce analytics | [Verified retail dashboard](https://github.com/amirnasresfahani01/ecommerce-customer-analytics/blob/main/docs/verified-retail-dashboard.md) — aggregate retail metrics and Python–Spark parity |
| Mental health activity | [Research gallery](https://github.com/amirnasresfahani01/mental-health-activity-analysis/blob/main/docs/visual-gallery.md) — observed aggregate contrast and synthetic feature verification |
| House price regression | [Verified evaluation](https://github.com/amirnasresfahani01/house-price-prediction/blob/main/docs/verified-baseline-evaluation.md) — Ridge versus median baseline |
| Titanic classification | [Verified evaluation](https://github.com/amirnasresfahani01/titanic-ml-project/blob/main/docs/verified-baseline-evaluation.md) — logistic regression versus majority baseline |

![Synthetic activity feature comparison](https://raw.githubusercontent.com/amirnasresfahani01/mental-health-activity-analysis/main/docs/assets/synthetic-activity-profiles.svg)

The figure above uses invented activity profiles, not participant observations. Each evaluation report distinguishes measured results, synthetic checks and limitations.

## Technical toolkit

| Area | Tools used in projects |
| --- | --- |
| Data analysis | Python, pandas, NumPy, Jupyter |
| Machine learning | scikit-learn |
| Data engineering | SQL, SQLite, MySQL, Apache Spark, Hadoop, MongoDB |
| Reproducibility | Git, uv, GitHub Actions, unittest |

## Working principles

- Separate measured results from planned experiments.
- Evaluate models against explicit baselines and held-out data.
- Document data provenance, preprocessing choices, and limitations.
- Keep sensitive research records and credentials out of public repositories.
