import os
import urllib.request
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Make sure all files save inside the project folder (not C:\WINDOWS\System32)
BASE_DIR = Path(__file__).resolve().parent
os.chdir(BASE_DIR)

print("STARTING PHASE 1...")
print("Working folder:", BASE_DIR)

# ---------------------------------------------------------
# 1. Load real-world dataset (Medical Cost / Insurance)
# ---------------------------------------------------------
csv_file = BASE_DIR / "insurance.csv"
url = "https://raw.githubusercontent.com/stedy/Machine-Learning-with-R-datasets/master/insurance.csv"

if not csv_file.exists():
    print("Downloading dataset...")
    urllib.request.urlretrieve(url, csv_file)

df = pd.read_csv(csv_file)
print("Dataset loaded:", df.shape)

# ---------------------------------------------------------
# 2. Dataset description and variable classification
# ---------------------------------------------------------
print("\nFirst 5 rows:")
print(df.head())

print("\nColumns:", list(df.columns))
print("\nMissing values:\n", df.isnull().sum())

# Categorical: sex, smoker, region
# Quantitative: age, bmi, children, charges

# Simple markdown table helper (no extra package needed)
def df_to_md(dataframe):
    cols = list(dataframe.columns)
    lines = [
        "| " + " | ".join(map(str, cols)) + " |",
        "|" + "|".join(["---"] * len(cols)) + "|",
    ]
    for _, row in dataframe.iterrows():
        lines.append("| " + " | ".join(map(str, row.values)) + " |")
    return "\n".join(lines)

# ---------------------------------------------------------
# 3. Frequency and relative-frequency tables
# ---------------------------------------------------------
def freq_table(series, name):
    freq = series.value_counts().sort_index()
    rel = (freq / len(series) * 100).round(2)
    table = pd.DataFrame({
        "Category": freq.index,
        "Frequency": freq.values,
        "Relative Frequency (%)": rel.values
    })
    print(f"\nFrequency Table for {name}:")
    print(table.to_string(index=False))
    return table

ft_smoker = freq_table(df["smoker"], "Smoker")
ft_sex = freq_table(df["sex"], "Sex")
ft_region = freq_table(df["region"], "Region")

# ---------------------------------------------------------
# 4. Descriptive statistics, quartiles, percentiles
# ---------------------------------------------------------
quant_cols = ["age", "bmi", "charges"]

summary_rows = []
for col in quant_cols:
    s = df[col]
    row = {
        "Variable": col,
        "Count": s.count(),
        "Mean": round(s.mean(), 2),
        "Median": round(s.median(), 2),
        "Mode": round(s.mode().iloc[0], 2),
        "Variance": round(s.var(), 2),
        "Std Dev": round(s.std(), 2),
        "Min": round(s.min(), 2),
        "Q1 (25%)": round(s.quantile(0.25), 2),
        "Q2 (50%)": round(s.quantile(0.50), 2),
        "Q3 (75%)": round(s.quantile(0.75), 2),
        "IQR": round(s.quantile(0.75) - s.quantile(0.25), 2),
        "P10": round(s.quantile(0.10), 2),
        "P90": round(s.quantile(0.90), 2),
        "Max": round(s.max(), 2),
    }
    summary_rows.append(row)

summary_df = pd.DataFrame(summary_rows)
print("\nDescriptive Statistics:")
print(summary_df.to_string(index=False))
summary_df.to_csv(BASE_DIR / "phase1_descriptive_stats.csv", index=False)

# Five-number summary for charges
charges = df["charges"]
five_num = {
    "Min": round(charges.min(), 2),
    "Q1": round(charges.quantile(0.25), 2),
    "Median": round(charges.median(), 2),
    "Q3": round(charges.quantile(0.75), 2),
    "Max": round(charges.max(), 2),
}
print("\nFive-number summary for charges:")
print(five_num)

# ---------------------------------------------------------
# 5. Z-scores for charges
# ---------------------------------------------------------
mean_c = charges.mean()
std_c = charges.std()
df["charges_zscore"] = ((df["charges"] - mean_c) / std_c).round(3)

print("\nFirst 5 z-scores for charges:")
print(df[["charges", "charges_zscore"]].head())

outliers_z = df[df["charges_zscore"].abs() > 2]
print(f"\nNumber of charges with |z-score| > 2: {len(outliers_z)}")

df.to_csv(BASE_DIR / "insurance_with_zscore.csv", index=False)

# ---------------------------------------------------------
# 6. Charts
# ---------------------------------------------------------
# Bar chart - smoker
smoker_counts = df["smoker"].value_counts()
plt.figure(figsize=(6, 4))
plt.bar(smoker_counts.index, smoker_counts.values, color=["steelblue", "tomato"])
plt.title("Bar Chart: Smoker Frequency")
plt.xlabel("Smoker")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(BASE_DIR / "phase1_bar_smoker.png", dpi=150)
plt.close()

# Pie chart - sex
sex_counts = df["sex"].value_counts()
plt.figure(figsize=(5, 5))
plt.pie(sex_counts.values, labels=sex_counts.index, autopct="%1.1f%%", startangle=90)
plt.title("Pie Chart: Sex Distribution")
plt.tight_layout()
plt.savefig(BASE_DIR / "phase1_pie_sex.png", dpi=150)
plt.close()

# Histogram for charges
plt.figure(figsize=(7, 4))
counts, bins, _ = plt.hist(charges, bins=10, color="skyblue", edgecolor="black", alpha=0.7)
plt.title("Histogram: Charges")
plt.xlabel("Charges")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(BASE_DIR / "phase1_histogram_charges.png", dpi=150)
plt.close()

# Frequency polygon
midpoints = (bins[:-1] + bins[1:]) / 2
plt.figure(figsize=(7, 4))
plt.plot(midpoints, counts, marker="o")
plt.title("Frequency Polygon: Charges")
plt.xlabel("Charges Midpoints")
plt.ylabel("Frequency")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(BASE_DIR / "phase1_freq_polygon_charges.png", dpi=150)
plt.close()

# Ogive (cumulative frequency)
cum_counts = np.cumsum(counts)
plt.figure(figsize=(7, 4))
plt.plot(bins[1:], cum_counts, marker="o", color="green")
plt.title("Ogive: Cumulative Frequency of Charges")
plt.xlabel("Charges Upper Boundary")
plt.ylabel("Cumulative Frequency")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(BASE_DIR / "phase1_ogive_charges.png", dpi=150)
plt.close()

# Box plot - charges by smoker
plt.figure(figsize=(8, 5))
df.boxplot(column="charges", by="smoker", grid=False)
plt.title("Box Plot: Charges by Smoker")
plt.suptitle("")
plt.xlabel("Smoker")
plt.ylabel("Charges")
plt.tight_layout()
plt.savefig(BASE_DIR / "phase1_boxplot_charges_by_smoker.png", dpi=150)
plt.close()

# Simple box plot for charges
plt.figure(figsize=(6, 4))
plt.boxplot(charges, vert=True, patch_artist=True)
plt.title("Box Plot: Charges")
plt.ylabel("Charges")
plt.tight_layout()
plt.savefig(BASE_DIR / "phase1_boxplot_charges.png", dpi=150)
plt.close()

# ---------------------------------------------------------
# 7. Write simple Phase 1 report
# ---------------------------------------------------------
report = f"""# Phase 1 Report — Dataset Selection and Descriptive Statistics

## 1. Dataset
- **Dataset name:** Medical Cost Personal Dataset (Insurance)
- **Source:** Kaggle / GitHub (stedy Machine-Learning-with-R-datasets)
- **Total rows (sample size n):** {len(df)}
- **Total columns:** {len(df.columns)}
- **Population:** All health insurance customers represented by this dataset.
- **Sample:** The {len(df)} individual customer records in `insurance.csv`.
- **Experimental unit:** One individual insurance customer.
- **Variables:**
  - Categorical: `sex`, `smoker`, `region`
  - Quantitative: `age`, `bmi`, `children`, `charges`

## 2. Frequency and Relative Frequency
### Smoker
{df_to_md(ft_smoker)}

### Sex
{df_to_md(ft_sex)}

### Region
{df_to_md(ft_region)}

## 3. Descriptive Statistics
{df_to_md(summary_df)}

## 4. Five-Number Summary for Charges
- Min = {five_num['Min']}
- Q1 = {five_num['Q1']}
- Median = {five_num['Median']}
- Q3 = {five_num['Q3']}
- Max = {five_num['Max']}

## 5. Z-scores
- Mean charges = {round(mean_c, 2)}
- Std dev charges = {round(std_c, 2)}
- Number of values with |z| > 2: {len(outliers_z)}

## 6. Charts created
- `phase1_bar_smoker.png` — Bar chart of smoker frequency
- `phase1_pie_sex.png` — Pie chart of sex distribution
- `phase1_histogram_charges.png` — Histogram of charges
- `phase1_freq_polygon_charges.png` — Frequency polygon of charges
- `phase1_ogive_charges.png` — Ogive of charges
- `phase1_boxplot_charges.png` — Box plot of charges
- `phase1_boxplot_charges_by_smoker.png` — Box plot of charges by smoker

## 7. Simple Interpretation
- Most customers in this dataset are non-smokers.
- Charges are right-skewed because the histogram has a long tail to the right.
- There are clear outliers in `charges` (some high-cost customers).
- Smokers tend to have much higher insurance charges than non-smokers, as seen in the box plot.
"""

(BASE_DIR / "Phase1_Report.md").write_text(report, encoding="utf-8")

print("\nPHASE 1 DONE.")
print("Created files inside:", BASE_DIR)
print("- Phase1_Report.md")
print("- phase1_descriptive_stats.csv")
print("- insurance_with_zscore.csv")
print("- insurance.csv")
print("- 7 chart PNG files")