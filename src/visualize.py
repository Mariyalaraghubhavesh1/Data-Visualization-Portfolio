"""Reproducible visual analytics for scikit-learn's diabetes dataset.

This is an educational visualization project, not a clinical prediction tool.
"""
from pathlib import Path
import json
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.datasets import load_diabetes

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
OUT.mkdir(parents=True, exist_ok=True)
sns.set_theme(style="whitegrid", context="notebook")


def save_plot(fig, filename: str) -> None:
    fig.tight_layout()
    fig.savefig(OUT / filename, dpi=180, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    dataset = load_diabetes(as_frame=True)
    df = dataset.frame.copy()
    feature_names = list(dataset.feature_names)
    target = "target"

    # Basic data-quality and descriptive summaries.
    df.describe().T.to_csv(OUT / "summary_statistics.csv")
    pd.DataFrame({
        "dtype": df.dtypes.astype(str),
        "missing_values": df.isna().sum(),
        "unique_values": df.nunique(),
    }).to_csv(OUT / "data_quality_report.csv")
    df.corr(numeric_only=True).to_csv(OUT / "correlation_matrix.csv")

    metadata = {
        "dataset": "scikit-learn diabetes dataset",
        "rows": int(df.shape[0]),
        "features": int(len(feature_names)),
        "missing_cells": int(df.isna().sum().sum()),
        "target": "quantitative disease-progression measure",
        "note": "Educational dataset; not for diagnosis or clinical decisions."
    }
    (OUT / "project_summary.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    # Target distribution.
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(df[target], kde=True, ax=ax)
    ax.set(title="Distribution of the target measure", xlabel="Target measure", ylabel="Records")
    save_plot(fig, "target_distribution.png")

    # Selected feature distributions and feature/target relationships.
    selected = ["bmi", "bp", "s5", "s3"]
    for feature in selected:
        fig, ax = plt.subplots(figsize=(8, 5))
        sns.histplot(df[feature], kde=True, ax=ax)
        ax.set(title=f"Distribution of {feature}", xlabel=feature, ylabel="Records")
        save_plot(fig, f"distribution_{feature}.png")

        fig, ax = plt.subplots(figsize=(8, 5))
        sns.regplot(
            data=df, x=feature, y=target, ax=ax,
            scatter_kws={"alpha": 0.5, "s": 24},
            line_kws={"linewidth": 2}
        )
        ax.set(title=f"{feature} vs target measure", ylabel="Target measure")
        save_plot(fig, f"{feature}_vs_target.png")

    # Correlation matrix.
    fig, ax = plt.subplots(figsize=(11, 9))
    sns.heatmap(df.corr(numeric_only=True), cmap="vlag", center=0, annot=True, fmt=".2f", ax=ax)
    ax.set_title("Diabetes dataset: feature correlation matrix")
    save_plot(fig, "correlation_matrix.png")

    # Quartile comparison: descriptive summaries only.
    quartile_labels = ["Q1 (lowest)", "Q2", "Q3", "Q4 (highest)"]
    df["bmi_quartile"] = pd.qcut(df["bmi"], q=4, labels=quartile_labels, duplicates="drop")
    grouped = df.groupby("bmi_quartile", observed=True)[target].agg(
        count="count", mean="mean", median="median", std="std"
    )
    grouped.to_csv(OUT / "target_by_bmi_quartile.csv")

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.boxplot(data=df, x="bmi_quartile", y=target, ax=ax)
    ax.set(title="Target measure across BMI quartiles", xlabel="BMI quartile", ylabel="Target measure")
    save_plot(fig, "target_by_bmi_quartile.png")

    # Compact text report.
    report = [
        "DATA VISUALIZATION PROJECT — SUMMARY",
        f"Rows: {df.shape[0]}",
        f"Numeric features: {len(feature_names)}",
        f"Missing cells: {int(df.isna().sum().sum())}",
        f"Duplicate rows: {int(df.duplicated().sum())}",
        "",
        "Target descriptive statistics:",
        df[target].describe().to_string(),
        "",
        "Interpretation: plots are descriptive; association is not causation.",
        "The target is not a diagnosis and must not be used for clinical decisions."
    ]
    (OUT / "analysis_summary.txt").write_text("\n".join(report), encoding="utf-8")
    print(f"VISUALIZATION PROJECT COMPLETED")
    print(f"Rows: {df.shape[0]} | Features: {len(feature_names)}")
    print(f"Missing cells: {int(df.isna().sum().sum())}")
    print(f"Outputs saved to: {OUT}")


if __name__ == "__main__":
    main()
