# Data Visualization Portfolio — Diabetes Dataset

A compact visualization project that turns the built-in scikit-learn diabetes dataset into clear, labeled charts and a reusable summary table.

## What it demonstrates
- Distribution plots for selected clinical measurements.
- Feature-versus-target scatter plots with trend lines.
- Correlation heatmap.
- Grouped target summaries and saved chart assets.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/visualize.py
```

All outputs are written to `outputs/`. Dataset access is provided by scikit-learn; no external file is required.

## Structure
```
src/visualize.py
outputs/                 # generated charts and CSV
requirements.txt
README.md
```

## Interpretation
The target is a quantitative disease-progression measure from the dataset, not an individual diagnosis or a clinical prediction service. Visual associations are descriptive and do not establish causation.

## Notebook and interview preparation
- **Jupyter notebook:** `notebooks/01_data_visualization.ipynb`
- **Interview / viva questions:** `docs/INTERVIEW_QA.md`
