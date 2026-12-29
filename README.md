# Data Visualization Portfolio — Diabetes Dataset

[![Python project checks](https://github.com/Mariyalaraghubhavesh1/Data-Visualization-Portfolio/actions/workflows/python-checks.yml/badge.svg)](https://github.com/Mariyalaraghubhavesh1/Data-Visualization-Portfolio/actions/workflows/python-checks.yml) · [Source code](src/visualize.py) · [Notebook](notebooks/01_data_visualization.ipynb) · [Interview Q&A](docs/INTERVIEW_QA.md)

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

The project uses `sklearn.datasets.load_diabetes(as_frame=True)`; no external download is required. The dataset contains 442 records, 10 baseline numerical features, and a quantitative target measure.

The target is a disease-progression measure from a research dataset. It is **not an individual diagnosis**, and the charts are not a clinical prediction service. This small educational dataset should not be used to make healthcare decisions.

## Tools and libraries

- Python 3.10+
- pandas and NumPy
- Matplotlib and Seaborn
- scikit-learn
- Jupyter Notebook

## Run locally

```bash
git clone https://github.com/Mariyalaraghubhavesh1/Data-Visualization-Portfolio.git
cd Data-Visualization-Portfolio

python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python src/visualize.py
```

To explore the notebook, open `notebooks/01_data_visualization.ipynb` in Jupyter or upload it to Google Colab and run all cells from top to bottom.

## Repository structure

```text
Data-Visualization-Portfolio/
├── docs/
│   └── INTERVIEW_QA.md
├── notebooks/
│   └── 01_data_visualization.ipynb
├── src/
│   └── visualize.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Generated outputs

The script creates an `outputs/` directory containing:

- `summary_statistics.csv` and `data_quality_report.csv`
- `correlation_matrix.csv` and `project_summary.json`
- Target and selected-feature distribution charts
- Feature-versus-target scatter/regression charts
- Correlation heatmap
- BMI-quartile target comparison chart and CSV
- `analysis_summary.txt`

Generated outputs are reproducible and excluded from Git by `.gitignore`.

## Methodology

1. Load the bundled dataset and inspect its structure.
2. Export descriptive statistics and data-quality checks.
3. Visualize the target and selected feature distributions.
4. Plot selected feature/target relationships.
5. Calculate and visualize pairwise correlations.
6. Compare target summaries across BMI quartiles.
7. Save chart assets and machine-readable summaries.

## Responsible interpretation

Correlation and trend lines describe patterns; they do not prove causation. The target is a research outcome measure, not a diagnosis. Do not interpret this project as medical advice or a clinical tool.

## Interview preparation

See [Interview / Viva Questions](docs/INTERVIEW_QA.md) for explanations of the charts, libraries, and project limitations.


## Portfolio overview

Explore the complete four-project Data Science portfolio in the [central project index](https://github.com/Mariyalaraghubhavesh1/Exploratory-Data-Analysis/blob/main/PORTFOLIO.md).

## Automated reproducibility and output artifacts

The GitHub Actions workflow runs the complete visualization script on every push and pull request, verifies the expected summary files and charts, and uploads the generated `outputs/` directory as an Actions artifact named `data-visualization-outputs`. Open the [Actions workflow](https://github.com/Mariyalaraghubhavesh1/Data-Visualization-Portfolio/actions/workflows/python-checks.yml), select a successful run, and download the artifact from its **Artifacts** section.
