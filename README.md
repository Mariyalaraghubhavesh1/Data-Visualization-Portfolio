# Data Visualization Portfolio — Diabetes Dataset

[![Python project checks](https://github.com/Mariyalaraghubhavesh1/Data-Visualization-Portfolio/actions/workflows/python-checks.yml/badge.svg)](https://github.com/Mariyalaraghubhavesh1/Data-Visualization-Portfolio/actions/workflows/python-checks.yml) · [Source code](src/visualize.py) · [Notebook](notebooks/01_data_visualization.ipynb) · [Interview Q&A](docs/INTERVIEW_QA.md) · [MIT License](LICENSE)

A reproducible Python data-visualization project using the diabetes dataset bundled with scikit-learn. It converts numerical data into clearly labeled charts and summary tables, with interpretation notes and a reproducible workflow.

**Author:** Mariyala Raghubhavesh  
**Focus:** Data Visualization, descriptive analytics, and visual communication

## Project objectives

- Inspect dataset dimensions, feature types, missing values, and duplicates.
- Summarize numerical features using descriptive statistics.
- Visualize the target measure and selected feature distributions.
- Explore selected feature-versus-target relationships with scatter plots and descriptive trend lines.
- Examine pairwise correlations using a heatmap.
- Compare the target measure across BMI quartiles.
- Export charts, CSV summaries, and a compact text/JSON report.

## Dataset

The project uses `sklearn.datasets.load_diabetes(as_frame=True)`; no external download is required. It contains 442 records, 10 baseline numerical features, and a quantitative target measure.

The target is a disease-progression measure from a research dataset. It is **not an individual diagnosis**, and these charts are not a clinical prediction service. This educational dataset must not be used to make healthcare decisions.

## Tools and libraries

Python 3.10+, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, and Jupyter Notebook.

## Run locally

```bash
git clone https://github.com/Mariyalaraghubhavesh1/Data-Visualization-Portfolio.git
cd Data-Visualization-Portfolio
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/visualize.py
```

Open `notebooks/01_data_visualization.ipynb` in Jupyter or Google Colab to explore the notebook.

## Repository structure

```text
Data-Visualization-Portfolio/
├── .github/workflows/python-checks.yml
├── docs/INTERVIEW_QA.md
├── notebooks/01_data_visualization.ipynb
├── screenshots/README.md
├── src/visualize.py
├── LICENSE
├── README.md
└── requirements.txt
```

## Generated outputs

The script creates an `outputs/` directory containing descriptive statistics, data-quality checks, a correlation matrix, a project summary, target and feature distribution charts, scatter/regression charts, a correlation heatmap, and BMI-quartile comparisons. Generated outputs are excluded from Git and can be reproduced locally.

## Methodology

1. Load the bundled dataset and inspect its structure.
2. Export descriptive statistics and data-quality checks.
3. Visualize target and selected feature distributions.
4. Plot selected feature/target relationships.
5. Calculate and visualize pairwise correlations.
6. Compare target summaries across BMI quartiles.
7. Save chart assets and machine-readable summaries.

## Responsible interpretation

Correlation and trend lines describe patterns; they do not prove causation. The target is a research outcome measure, not a diagnosis. This project is not medical advice or a clinical tool.

## Screenshots

See [screenshot capture instructions](screenshots/README.md). Add genuine captures from a completed local run.

## Interview preparation

See [Interview / Viva Questions](docs/INTERVIEW_QA.md).

## Portfolio overview

Explore the Data Science projects in the [central project index](https://github.com/Mariyalaraghubhavesh1/Exploratory-Data-Analysis/blob/main/PORTFOLIO.md).

## Automated checks and reproducibility

GitHub Actions runs the visualization script, verifies expected outputs, and uploads generated artifacts. See the [Actions workflow](https://github.com/Mariyalaraghubhavesh1/Data-Visualization-Portfolio/actions/workflows/python-checks.yml).

## License

Distributed under the [MIT License](LICENSE).
