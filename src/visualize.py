"""Create a set of publication-friendly visualizations for the diabetes dataset."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_diabetes

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
sns.set_theme(style="whitegrid", context="talk")

def main():
    data = load_diabetes(as_frame=True)
    df = data.frame.copy()
    target = "target"
    features = ["bmi", "bp", "s5", "s3"]
    df.describe().T.to_csv(OUT / "summary_statistics.csv")

    for feature in features:
        fig, ax = plt.subplots(figsize=(8, 5))
        sns.histplot(df[feature], kde=True, ax=ax)
        ax.set(title=f"Distribution of {feature}", xlabel=feature, ylabel="Observations")
        fig.tight_layout()
        fig.savefig(OUT / f"distribution_{feature}.png", dpi=180)
        plt.close(fig)

        fig, ax = plt.subplots(figsize=(8, 5))
        sns.regplot(data=df, x=feature, y=target, scatter_kws={"alpha": 0.55}, line_kws={"linewidth": 2}, ax=ax)
        ax.set(title=f"{feature} vs disease-progression measure", ylabel="Target measure")
        fig.tight_layout()
        fig.savefig(OUT / f"{feature}_vs_target.png", dpi=180)
        plt.close(fig)

    plt.figure(figsize=(10, 8))
    sns.heatmap(df.corr(numeric_only=True), annot=True, fmt=".2f", cmap="vlag", center=0)
    plt.title("Diabetes dataset correlation matrix")
    plt.tight_layout()
    plt.savefig(OUT / "correlation_matrix.png", dpi=180)
    plt.close()

    grouped = df.assign(bmi_group=pd.qcut(df["bmi"], q=4, labels=["Q1", "Q2", "Q3", "Q4"]))
    grouped.groupby("bmi_group", observed=True)[target].agg(["count", "mean", "median"]).to_csv(OUT / "target_by_bmi_quartile.csv")
    print(f"Saved visualization assets and summaries to {OUT}")

if __name__ == "__main__":
    main()
