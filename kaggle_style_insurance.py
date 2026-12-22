import os
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
os.chdir(BASE_DIR)

print("STARTING KAGGLE-STYLE ANALYSIS ON INSURANCE DATASET...")

csv_file = BASE_DIR / "insurance.csv"
df = pd.read_csv(csv_file)

# Simple markdown table helper (no tabulate needed)
def df_to_md(d, include_index=True):
    d = d.copy()
    if include_index:
        d = d.reset_index()
    cols = list(d.columns)
    lines = [
        "| " + " | ".join(map(str, cols)) + " |",
        "|" + "|".join(["---"] * len(cols)) + "|",
    ]
    for _, row in d.iterrows():
        lines.append("| " + " | ".join(map(str, row.values)) + " |")
    return "\n".join(lines)

# 1. Dataset Info
print("\n--- Dataset Info ---")
df.info()
print("\nShape:", df.shape)
print("\nMissing values:\n", df.isnull().sum())

# 2. Summary statistics
print("\n--- Describe (Numeric) ---")
desc = df.describe().round(2)
print(desc)

# 3. Skewness
num_cols = ["age", "bmi", "children", "charges"]
skew = df[num_cols].skew().round(3)
print("\n--- Skewness ---")
print(skew)

# 4. Correlation Heatmap
corr = df[num_cols].corr().round(3)
print("\n--- Correlation Matrix ---")
print(corr)

plt.figure(figsize=(6, 5))
im = plt.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
plt.colorbar(im)
plt.xticks(range(len(num_cols)), num_cols, rotation=45)
plt.yticks(range(len(num_cols)), num_cols)
for i in range(len(num_cols)):
    for j in range(len(num_cols)):
        plt.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center", color="black")
plt.title("Correlation Heatmap (Insurance Dataset)")
plt.tight_layout()
plt.savefig(BASE_DIR / "kaggle_style_correlation_heatmap.png", dpi=150)
plt.close()

# 5. Groupby comparisons
g_smoker = df.groupby("smoker")["charges"].agg(["count", "mean", "median", "std"]).round(2)
g_sex = df.groupby("sex")["charges"].agg(["count", "mean", "median", "std"]).round(2)
g_region = df.groupby("region")["charges"].agg(["count", "mean", "median", "std"]).round(2)

print("\n--- Mean Charges by Smoker ---")
print(g_smoker)
print("\n--- Mean Charges by Sex ---")
print(g_sex)
print("\n--- Mean Charges by Region ---")
print(g_region)

# Bar plots
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

axes[0].bar(g_smoker.index, g_smoker["mean"], color=["steelblue", "tomato"])
axes[0].set_title("Average Charges: Smoker vs Non-Smoker")
axes[0].set_ylabel("Mean Charges")
axes[0].grid(axis="y", alpha=0.3)

axes[1].bar(g_region.index, g_region["mean"], color="mediumseagreen")
axes[1].set_title("Average Charges by Region")
axes[1].set_ylabel("Mean Charges")
axes[1].tick_params(axis="x", rotation=20)
axes[1].grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig(BASE_DIR / "kaggle_style_group_comparison.png", dpi=150)
plt.close()

# 6. Report
report = f"""# Kaggle-Style EDA Report — Insurance Dataset

## 1. Dataset Overview
- Rows: {df.shape[0]}, Columns: {df.shape[1]}
- Missing values: {int(df.isnull().sum().sum())}
- Numeric columns: {num_cols}
- Categorical columns: ["sex", "smoker", "region"]

## 2. Summary Statistics (Numeric)
{df_to_md(desc)}

## 3. Skewness
- age: {skew['age']:.3f}
- bmi: {skew['bmi']:.3f}
- children: {skew['children']:.3f}
- charges: {skew['charges']:.3f} (right-skewed)

## 4. Correlation Matrix
{df_to_md(corr)}

Chart saved: `kaggle_style_correlation_heatmap.png`

## 5. Group Comparison (Categorical vs Charges)

### By Smoker
{df_to_md(g_smoker)}

### By Sex
{df_to_md(g_sex)}

### By Region
{df_to_md(g_region)}

Chart saved: `kaggle_style_group_comparison.png`

## 6. Key Insights (Kaggle-Style Conclusion)
1. Smokers have much higher average charges ({g_smoker.loc['yes','mean']:.2f}) than non-smokers ({g_smoker.loc['no','mean']:.2f}).
2. Charges are right-skewed (skewness = {skew['charges']:.2f}) with many high-cost outliers.
3. Age has weak positive correlation with charges ({corr.loc['age','charges']:.2f}); BMI has very weak correlation ({corr.loc['bmi','charges']:.2f}).
4. Region means are relatively close (12,346.94 to 14,735.41), so region is less influential than smoking status.
"""

(BASE_DIR / "Insurance_Kaggle_Style_Report.md").write_text(report, encoding="utf-8")

print("\nDONE.")
print("Created files:")
print("- Insurance_Kaggle_Style_Report.md")
print("- kaggle_style_correlation_heatmap.png")
print("- kaggle_style_group_comparison.png")