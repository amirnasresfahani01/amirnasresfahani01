# Amir Nasr Esfahani

![Amir Nasr Esfahani — Applied AI, Data Science and Data Engineering](assets/portfolio-banner.svg)

**Applied Machine Learning | Data Science | Data Engineering**

I build reproducible Python workflows for statistical analysis, machine learning and data processing. My research interests include digital mental health, wearable sensing and time-series analysis. This portfolio emphasizes working implementations, documented evaluations and transparent limitations.

## Featured research · Digital mental health

### [Mental Health & Activity Data Analysis](https://github.com/amirnasresfahani01/mental-health-activity-analysis)

[![Research checks](https://github.com/amirnasresfahani01/mental-health-activity-analysis/actions/workflows/repository-checks.yml/badge.svg?branch=main)](https://github.com/amirnasresfahani01/mental-health-activity-analysis/actions) [![Locked environment](https://github.com/amirnasresfahani01/mental-health-activity-analysis/actions/workflows/locked-restore.yml/badge.svg?branch=main)](https://github.com/amirnasresfahani01/mental-health-activity-analysis/actions)

A research prototype for minute-level actigraphy: streaming validation, participant-level summaries, group comparisons, bootstrap uncertainty, independent reproduction, synthetic regression and rest-activity feature extraction.

[![Observed aggregate activity comparison](https://raw.githubusercontent.com/amirnasresfahani01/mental-health-activity-analysis/main/docs/assets/depresjon-activity-contrast.png)](https://github.com/amirnasresfahani01/mental-health-activity-analysis/blob/main/docs/depresjon-aggregate-report.md)

**55 participants · 1,481,760 included minute observations** in the documented exploratory comparison. Participant-level inference, not clinical diagnosis or causation.

[Aggregate report](https://github.com/amirnasresfahani01/mental-health-activity-analysis/blob/main/docs/depresjon-aggregate-report.md) · [Visual research gallery](https://github.com/amirnasresfahani01/mental-health-activity-analysis/blob/main/docs/visual-gallery.md) · [Code and setup](https://github.com/amirnasresfahani01/mental-health-activity-analysis#run-the-synthetic-prototype)

## Selected projects

| Project | Engineering focus | Recorded evidence |
| --- | --- | --- |
| [E-Commerce Customer Analytics](https://github.com/amirnasresfahani01/ecommerce-customer-analytics) | Data validation, RFM, Spark, Hadoop, SQL | [541,909 input rows; verified Python–Spark aggregation parity](https://github.com/amirnasresfahani01/ecommerce-customer-analytics/blob/main/docs/verified-retail-dashboard.md) |
| [House Price Prediction](https://github.com/amirnasresfahani01/house-price-prediction) | Regression, preprocessing pipelines, cross-validation | [Ridge test MAE 22,331.01 vs median baseline 59,568.25](https://github.com/amirnasresfahani01/house-price-prediction/blob/main/docs/verified-baseline-evaluation.md) |
| [Titanic Machine Learning](https://github.com/amirnasresfahani01/titanic-ml-project) | Classification, feature engineering, baseline evaluation | [80.45% test accuracy; positive-class F1 0.7244](https://github.com/amirnasresfahani01/titanic-ml-project/blob/main/docs/verified-baseline-evaluation.md) |
| [Local File Indexing & Search](https://github.com/amirnasresfahani01/local-file-indexing-and-search-engine) | SQLite, HTML parsing, CLI, performance testing | [1,000 synthetic files; 100 expected matches verified](https://github.com/amirnasresfahani01/local-file-indexing-and-search-engine/blob/main/docs/measured-benchmark.md) |

Recorded metrics come from the cited reports and runs; they are not live counters or guarantees of generalization.

## Visual evidence

[![Retail pipeline dashboard](https://raw.githubusercontent.com/amirnasresfahani01/ecommerce-customer-analytics/main/images/verified-retail-dashboard.svg)](https://github.com/amirnasresfahani01/ecommerce-customer-analytics/blob/main/docs/verified-retail-dashboard.md)

[Regression evaluation](https://github.com/amirnasresfahani01/house-price-prediction/blob/main/docs/verified-baseline-evaluation.md) · [Classification evaluation](https://github.com/amirnasresfahani01/titanic-ml-project/blob/main/docs/verified-baseline-evaluation.md) · [Search performance](https://github.com/amirnasresfahani01/local-file-indexing-and-search-engine/blob/main/docs/measured-benchmark.md) · [Synthetic rest-activity figures](https://github.com/amirnasresfahani01/mental-health-activity-analysis/blob/main/docs/visual-gallery.md)

## Technical toolkit

| Domain | Tools and methods used in projects |
| --- | --- |
| Programming & analysis | Python, SQL, NumPy, pandas, Jupyter |
| Applied ML | scikit-learn, regression, classification, preprocessing, cross-validation |
| Statistical computing | Bootstrap, effect sizes, OLS, HC3, influence diagnostics |
| Data engineering | Apache Spark, Hadoop, SQLite, MySQL, MongoDB, Docker |
| Visualization | Matplotlib, Seaborn, reproducible SVG reports |
| Engineering quality | Git, GitHub Actions, unittest, uv, locked environments |

## Engineering principles

- Validate inputs, preserve provenance and document preprocessing.
- Use explicit baselines, held-out evaluation and participant-aware research design.
- Distinguish observed results from synthetic examples and planned experiments.
- Keep sensitive data and credentials outside public repositories.

[Explore all repositories](https://github.com/amirnasresfahani01?tab=repositories)
