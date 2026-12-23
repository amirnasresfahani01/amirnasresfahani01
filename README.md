[![Amir Nasr Esfahani — Applied AI, Data Science and Data Engineering](assets/portfolio-banner.svg)](https://amirnasresfahani01.github.io/amirnasresfahani01/)

<p align="center">
  <a href="https://amirnasresfahani01.github.io/amirnasresfahani01/"><img src="assets/portfolio-link.svg" width="144" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/amirnasresfahani/"><img src="assets/linkedin-link.svg" width="144" alt="LinkedIn"></a>
  <a href="docs/Amir-Nasr-Esfahani-CV.pdf"><img src="assets/resume-link.svg" width="144" alt="Resume"></a>
</p>

## Applied machine learning and data engineering

I study how wrist activity varies across groups and build Python and SQL pipelines for retail analytics, regression and classification. Each project links to its evaluation, source code and limitations.

[Interactive reports](https://amirnasresfahani01.github.io/amirnasresfahani01/#reports) · [Research](#featured-research--digital-mental-health) · [Projects](#selected-projects) · [Visual gallery](VISUALS.md) · [Project covers](COVERS.md) · [Evidence index](EVIDENCE.md) · [Engineering activity](ACTIVITY.md) · [Quality checks](https://github.com/amirnasresfahani01/amirnasresfahani01/actions/workflows/portfolio-quality.yml)

[Download the five project reports](docs/project-reports.pdf) · [Explore three engineering labs](labs/README.md)

### Results at a glance

| Project | Recorded result |
| --- | --- |
| [Wearable activity](https://github.com/amirnasresfahani01/mental-health-activity-analysis) | 55 participants; 1,481,760 included minutes |
| [Retail analytics](https://github.com/amirnasresfahani01/ecommerce-customer-analytics) | 392,692 accepted of 541,909 source rows |
| [Housing regression](https://github.com/amirnasresfahani01/house-price-prediction) | 62.51% lower held-out MAE vs median |
| [Titanic classification](https://github.com/amirnasresfahani01/titanic-ml-project) | 80.45% accuracy; F1 0.7244 |
| [Local file search](https://github.com/amirnasresfahani01/local-file-indexing-and-search-engine) | 100 of 100 expected matches |

[View the five-project snapshot](assets/evidence-overview.svg) · [Check sources and measurement limits](EVIDENCE.md)

## Featured research · Digital mental health

### [Mental Health & Activity Data Analysis](https://github.com/amirnasresfahani01/mental-health-activity-analysis)

[![Research checks](https://github.com/amirnasresfahani01/mental-health-activity-analysis/actions/workflows/repository-checks.yml/badge.svg?branch=main)](https://github.com/amirnasresfahani01/mental-health-activity-analysis/actions) [![Locked environment](https://github.com/amirnasresfahani01/mental-health-activity-analysis/actions/workflows/locked-restore.yml/badge.svg?branch=main)](https://github.com/amirnasresfahani01/mental-health-activity-analysis/actions)

A research prototype for minute-level actigraphy: streaming validation, participant-level summaries, group comparisons, bootstrap uncertainty, independent reproduction, synthetic regression and rest-activity feature extraction.

[![Observed aggregate activity comparison](https://raw.githubusercontent.com/amirnasresfahani01/mental-health-activity-analysis/main/docs/assets/depresjon-activity-contrast.png)](https://github.com/amirnasresfahani01/mental-health-activity-analysis/blob/main/docs/depresjon-aggregate-report.md)

**55 participants · 1,481,760 included minute observations** in the documented exploratory comparison. Participant-level inference, not clinical diagnosis or causation.

[Aggregate report](https://github.com/amirnasresfahani01/mental-health-activity-analysis/blob/main/docs/depresjon-aggregate-report.md) · [Visual research gallery](https://github.com/amirnasresfahani01/mental-health-activity-analysis/blob/main/docs/visual-gallery.md) · [Code and setup](https://github.com/amirnasresfahani01/mental-health-activity-analysis#run-the-synthetic-prototype)

## Selected projects

### [E-Commerce Customer Analytics](https://github.com/amirnasresfahani01/ecommerce-customer-analytics)

[![Automated checks](https://github.com/amirnasresfahani01/ecommerce-customer-analytics/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/amirnasresfahani01/ecommerce-customer-analytics/actions)

PostgreSQL · Python · Apache Spark · RFM segmentation

**392,692 accepted sales lines across 37 countries.** The [SQL integration report](https://github.com/amirnasresfahani01/ecommerce-customer-analytics/blob/main/advanced_sql/phase8/FINAL_REPORT.md) checks row decisions and customer totals against Python.

[View report and methodology](https://github.com/amirnasresfahani01/ecommerce-customer-analytics/blob/main/docs/verified-retail-dashboard.md) · [Source code](https://github.com/amirnasresfahani01/ecommerce-customer-analytics)

<details>
<summary>View evaluation figure</summary>

[![E-Commerce Customer Analytics — recorded evaluation](https://raw.githubusercontent.com/amirnasresfahani01/ecommerce-customer-analytics/main/images/verified-retail-dashboard.svg)](https://github.com/amirnasresfahani01/ecommerce-customer-analytics/blob/main/docs/verified-retail-dashboard.md)

</details>

### [House Price Prediction](https://github.com/amirnasresfahani01/house-price-prediction)

[![Automated checks](https://github.com/amirnasresfahani01/house-price-prediction/actions/workflows/baseline.yml/badge.svg?branch=main)](https://github.com/amirnasresfahani01/house-price-prediction/actions)

Regression · preprocessing · five-fold cross-validation

**62.51% lower held-out MAE than median baseline.**

[View report and methodology](https://github.com/amirnasresfahani01/house-price-prediction/blob/main/docs/verified-baseline-evaluation.md) · [Source code](https://github.com/amirnasresfahani01/house-price-prediction)

<details>
<summary>View evaluation figure</summary>

[![House Price Prediction — recorded evaluation](https://raw.githubusercontent.com/amirnasresfahani01/house-price-prediction/main/assets/verified-baseline-evaluation.svg)](https://github.com/amirnasresfahani01/house-price-prediction/blob/main/docs/verified-baseline-evaluation.md)

</details>

### [Titanic Machine Learning](https://github.com/amirnasresfahani01/titanic-ml-project)

[![Automated checks](https://github.com/amirnasresfahani01/titanic-ml-project/actions/workflows/baseline.yml/badge.svg?branch=main)](https://github.com/amirnasresfahani01/titanic-ml-project/actions)

Classification · feature engineering · stratified evaluation

**80.45% held-out accuracy · positive-class F1 0.7244.**

[View report and methodology](https://github.com/amirnasresfahani01/titanic-ml-project/blob/main/docs/verified-baseline-evaluation.md) · [Source code](https://github.com/amirnasresfahani01/titanic-ml-project)

<details>
<summary>View evaluation figure</summary>

[![Titanic Machine Learning — recorded evaluation](https://raw.githubusercontent.com/amirnasresfahani01/titanic-ml-project/main/assets/verified-baseline-evaluation.svg)](https://github.com/amirnasresfahani01/titanic-ml-project/blob/main/docs/verified-baseline-evaluation.md)

</details>

### [Local File Indexing & Search](https://github.com/amirnasresfahani01/local-file-indexing-and-search-engine)

[![Automated checks](https://github.com/amirnasresfahani01/local-file-indexing-and-search-engine/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/amirnasresfahani01/local-file-indexing-and-search-engine/actions)

SQLite · HTML parsing · CLI · performance testing

**1,000 synthetic files · all 100 expected matches verified.**

[View report and methodology](https://github.com/amirnasresfahani01/local-file-indexing-and-search-engine/blob/main/docs/measured-benchmark.md) · [Source code](https://github.com/amirnasresfahani01/local-file-indexing-and-search-engine)

<details>
<summary>View evaluation figure</summary>

[![Local File Indexing & Search — recorded evaluation](https://raw.githubusercontent.com/amirnasresfahani01/local-file-indexing-and-search-engine/main/assets/search-benchmark.svg)](https://github.com/amirnasresfahani01/local-file-indexing-and-search-engine/blob/main/docs/measured-benchmark.md)

</details>

Recorded metrics are historical, linked to their evidence, and not live counters or guarantees of generalization.

## Technical toolkit

[![Technical toolkit: applied ML, statistical computing, data engineering and software engineering](assets/technical-toolkit.svg)](EVIDENCE.md)

| Domain | Tools and methods used in projects |
| --- | --- |
| Programming & analysis | Python, SQL, NumPy, pandas, Jupyter |
| Applied ML | scikit-learn, regression, classification, preprocessing, cross-validation |
| Statistical computing | Bootstrap, effect sizes, OLS, HC3, influence diagnostics |
| Data engineering | Apache Spark, Hadoop, SQLite, MySQL, MongoDB, Docker |
| Visualization | Matplotlib, Seaborn, reproducible SVG reports |
| Engineering quality | Git, GitHub Actions, unittest, uv, locked environments |

## Project architecture

<details>
<summary>Explore the processing flows of all five projects</summary>

[![Simplified processing flows for the five projects](assets/project-architecture.svg)](VISUALS.md)

The diagram summarizes existing implementations, not production deployments.

</details>

## Portfolio website

[Visit the website](https://amirnasresfahani01.github.io/amirnasresfahani01/) · [Static portfolio source](docs/index.html) · [Local preview and GitHub Pages setup](docs/README.md)

The standalone responsive portfolio is versioned here. [Browser verification report](BROWSER.md) · [![Browser checks](https://github.com/amirnasresfahani01/amirnasresfahani01/actions/workflows/browser-rendering.yml/badge.svg?branch=main)](https://github.com/amirnasresfahani01/amirnasresfahani01/actions/workflows/browser-rendering.yml)

In the previous browser report, 24 recorded viewport/theme scenarios passed across Chromium, Firefox and WebKit, including 1,824 targeted text contrast comparisons. GitHub Pages serves the site from the docs directory on main.

## Engineering activity

[![Repository-level engineering activity snapshot](assets/engineering-activity.svg)](ACTIVITY.md)

[Counting method and source repositories](ACTIVITY.md) · Fixed snapshot; not personal contribution counts.

## Engineering principles

- Validate inputs, preserve provenance and document preprocessing.
- Use explicit baselines, held-out evaluation and participant-aware research design.
- Distinguish observed results from synthetic examples and planned experiments.
- Keep sensitive data and credentials outside public repositories.

[Explore all repositories](https://github.com/amirnasresfahani01?tab=repositories)
