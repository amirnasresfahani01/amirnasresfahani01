[![Amir Nasr Esfahani — Data science for health and human behaviour](assets/portfolio-banner.svg)](https://amirnasresfahani01.github.io/amirnasresfahani01/)

<p align="center">
  <a href="https://amirnasresfahani01.github.io/amirnasresfahani01/"><img src="assets/portfolio-link.svg" width="144" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/amirnasresfahani/"><img src="assets/linkedin-link.svg" width="144" alt="LinkedIn"></a>
  <a href="docs/Amir-Nasr-Esfahani-CV.pdf"><img src="assets/resume-link.svg" width="144" alt="Resume"></a>
</p>

I use data analysis and machine learning to study health and human behaviour. My main project asks how everyday movement, recorded by wrist sensors, differs between people with depression and healthy controls. I also build tested Python and SQL pipelines for prediction and customer analytics.

**Research interests:** digital mental health · wearable and behavioural time series · psychology and behavioural data · reproducible statistics and machine learning

## Featured research

### [Wrist activity and depression](https://github.com/amirnasresfahani01/mental-health-activity-analysis)

[![Difference in mean activity between the depression and control cohorts: −44.54 counts per minute, 95% bootstrap interval −84.98 to −2.07](https://raw.githubusercontent.com/amirnasresfahani01/mental-health-activity-analysis/main/docs/assets/depresjon-activity-contrast.png)](https://github.com/amirnasresfahani01/mental-health-activity-analysis/blob/main/docs/depresjon-aggregate-report.md)

- **Data:** 55 participants and 1,481,760 minutes from the public Depresjon dataset
- **Result:** 44.54 fewer activity counts per minute in the depression cohort (95% interval 2.07 to 84.98 fewer; Hedges' g = −0.535)
- **Method:** participant-level comparison with bootstrap uncertainty, reproduced by a second implementation
- **Limits:** exploratory and unadjusted, so it does not support diagnosis or causal claims

[Read the report](https://github.com/amirnasresfahani01/mental-health-activity-analysis/blob/main/docs/depresjon-aggregate-report.md) · [Interactive version](https://amirnasresfahani01.github.io/amirnasresfahani01/report-4.html) · [Code](https://github.com/amirnasresfahani01/mental-health-activity-analysis)

## Selected projects

| Project | What it shows | Result | Tools |
| --- | --- | --- | --- |
| [Customer analytics](https://github.com/amirnasresfahani01/ecommerce-customer-analytics) | Behavioural segmentation and an SQL pipeline checked row by row against Python | 541,909 rows processed; 4,338 customers segmented ([report](https://github.com/amirnasresfahani01/ecommerce-customer-analytics/blob/main/docs/verified-retail-dashboard.md)) | PostgreSQL, Python, Spark |
| [House prices](https://github.com/amirnasresfahani01/house-price-prediction) | Regression with leakage-free preprocessing and SHAP explanations | 62.51% lower test error (MAE) than a median baseline ([report](https://github.com/amirnasresfahani01/house-price-prediction/blob/main/docs/verified-baseline-evaluation.md)) | scikit-learn, CatBoost, XGBoost |
| [Titanic survival](https://github.com/amirnasresfahani01/titanic-ml-project) | Classification judged on more than accuracy | ROC AUC 0.843; F1 0.724 on 179 test passengers ([report](https://github.com/amirnasresfahani01/titanic-ml-project/blob/main/docs/verified-baseline-evaluation.md)) | scikit-learn, pandas |
| [Local file search](https://github.com/amirnasresfahani01/local-file-indexing-and-search-engine) | Information retrieval with BM25 ranking | 100 of 100 expected matches in a synthetic benchmark ([report](https://github.com/amirnasresfahani01/local-file-indexing-and-search-engine/blob/main/docs/measured-benchmark.md)) | SQLite FTS5, Python |

## How I work

- Treat the participant, not the measurement, as the unit of analysis.
- Compare every model with a simple baseline on data it has not seen.
- Report uncertainty and limitations next to the result.
- Keep human data out of public repositories, and label synthetic data clearly.

## Tools

**Analysis and machine learning:** Python, pandas, NumPy, scikit-learn, CatBoost, XGBoost, SHAP<br>
**Statistics:** bootstrap, effect sizes, permutation tests, OLS with HC3 errors, cross-validation<br>
**Data and engineering:** SQL, PostgreSQL, SQLite, Spark, Docker, Git, GitHub Actions

<details>
<summary>More: figures, evidence and engineering details</summary>

- [Evidence index](EVIDENCE.md): the source behind each reported number
- [Visual gallery](VISUALS.md) and [project covers](COVERS.md)
- [Five project reports as one PDF](docs/project-reports.pdf)
- [Engineering labs](labs/README.md): retrieval, event streaming and model monitoring
- [Engineering activity](ACTIVITY.md) and [browser checks](BROWSER.md)
- Diagrams: [results overview](assets/evidence-overview.svg), [toolkit](assets/technical-toolkit.svg), [project architecture](assets/project-architecture.svg), [activity snapshot](assets/engineering-activity.svg)

</details>

Results are recorded evaluations from the linked reports, not live figures.
