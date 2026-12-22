import os
from pathlib import Path
from math import comb

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
os.chdir(BASE_DIR)

print("STARTING PHASE 2...")
print("Working folder:", BASE_DIR)

# ---------------------------------------------------------
# Load dataset
# ---------------------------------------------------------
csv_file = BASE_DIR / "insurance.csv"
if not csv_file.exists():
    raise FileNotFoundError("insurance.csv not found. Run phase1.py first.")

df = pd.read_csv(csv_file)
n = len(df)
print("Dataset loaded:", df.shape)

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
# 1. Covariance and correlation coefficient
#    Quantitative variables: age and charges
#    (also compute bmi and charges for comparison)
# ---------------------------------------------------------
x = df["age"].astype(float)
y = df["charges"].astype(float)

cov_xy = np.cov(x, y, ddof=1)[0, 1]          # sample covariance
corr_xy = np.corrcoef(x, y)[0, 1]             # Pearson correlation

x2 = df["bmi"].astype(float)
cov_bmi = np.cov(x2, y, ddof=1)[0, 1]
corr_bmi = np.corrcoef(x2, y)[0, 1]

print(f"\nCovariance(age, charges) = {cov_xy:.4f}")
print(f"Correlation(age, charges) = {corr_xy:.4f}")
print(f"Covariance(bmi, charges) = {cov_bmi:.4f}")
print(f"Correlation(bmi, charges) = {corr_bmi:.4f}")

# ---------------------------------------------------------
# 2. Simple least-squares linear regression
#    Model: charges = b0 + b1 * age
# ---------------------------------------------------------
x_mean = x.mean()
y_mean = y.mean()

b1 = ((x - x_mean) * (y - y_mean)).sum() / ((x - x_mean) ** 2).sum()
b0 = y_mean - b1 * x_mean

y_pred = b0 + b1 * x
ss_res = ((y - y_pred) ** 2).sum()
ss_tot = ((y - y_mean) ** 2).sum()
r_squared = 1 - ss_res / ss_tot

print(f"\nLinear Regression: charges = {b0:.2f} + {b1:.4f} * age")
print(f"R-squared = {r_squared:.4f}")

# Save regression results table
reg_table = pd.DataFrame({
    "Quantity": [
        "Intercept (b0)",
        "Slope (b1)",
        "R-squared",
        "Correlation (r)"
    ],
    "Value": [
        round(b0, 4),
        round(b1, 4),
        round(r_squared, 4),
        round(corr_xy, 4)
    ]
})
reg_table.to_csv(BASE_DIR / "phase2_regression_summary.csv", index=False)

# Scatter plot + regression line
plt.figure(figsize=(8, 5))
plt.scatter(x, y, alpha=0.4, s=15, label="Observed data")
age_sorted = np.sort(x.unique())
plt.plot(age_sorted, b0 + b1 * age_sorted, color="red", linewidth=2, label="Least-squares line")
plt.title("Scatter Plot with Least-Squares Regression: Age vs Charges")
plt.xlabel("Age")
plt.ylabel("Charges")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(BASE_DIR / "phase2_scatter_regression_age_charges.png", dpi=150)
plt.close()

# Optional second scatter: BMI vs charges
b1_bmi = ((x2 - x2.mean()) * (y - y_mean)).sum() / ((x2 - x2.mean()) ** 2).sum()
b0_bmi = y_mean - b1_bmi * x2.mean()
plt.figure(figsize=(8, 5))
plt.scatter(x2, y, alpha=0.4, s=15, color="teal")
bmi_sorted = np.sort(x2.values)
plt.plot(bmi_sorted, b0_bmi + b1_bmi * bmi_sorted, color="orange", linewidth=2)
plt.title("Scatter Plot with Least-Squares Line: BMI vs Charges")
plt.xlabel("BMI")
plt.ylabel("Charges")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(BASE_DIR / "phase2_scatter_regression_bmi_charges.png", dpi=150)
plt.close()

# ---------------------------------------------------------
# 3. Sample space, events, probability rules
# ---------------------------------------------------------
# Events relevant to the dataset:
# A = customer is a smoker
# B = customer has bmi >= 30 (obese)
# C = customer is from southeast region
# D = charges > mean charges (high-cost customer)

A = df["smoker"] == "yes"
B = df["bmi"] >= 30
C = df["region"] == "southeast"
D = df["charges"] > y_mean

p_A = A.mean()
p_B = B.mean()
p_C = C.mean()
p_D = D.mean()

p_A_and_B = (A & B).mean()
p_A_or_B = (A | B).mean()
p_not_A = 1 - p_A

print(f"\nP(Smoker) = {p_A:.4f}")
print(f"P(Obese, BMI>=30) = {p_B:.4f}")
print(f"P(Southeast) = {p_C:.4f}")
print(f"P(High charges > mean) = {p_D:.4f}")
print(f"P(Smoker AND Obese) = {p_A_and_B:.4f}")
print(f"P(Smoker OR Obese) = {p_A_or_B:.4f}")
print(f"P(Not Smoker) = {p_not_A:.4f}")

# Verify addition rule
addition_check = p_A + p_B - p_A_and_B
print(f"Addition rule check: P(A)+P(B)-P(A∩B) = {addition_check:.4f}")

# ---------------------------------------------------------
# 4. Counting principles
# ---------------------------------------------------------
# Categories: sex(2) x smoker(2) x region(4) = 16 possible profile combinations
n_combinations_categories = 2 * 2 * 4

# Number of ways to choose 2 customers from n (without replacement)
n_choose_2 = comb(n, 2)

# Number of ways to choose 1 smoker and 1 non-smoker
n_smokers = int(A.sum())
n_non_smokers = int((~A).sum())
n_smoker_nonsmoker_pairs = n_smokers * n_non_smokers

print(f"\nPossible sex x smoker x region combinations = {n_combinations_categories}")
print(f"C({n}, 2) = {n_choose_2}")
print(f"Smoker x non-smoker pairs = {n_smoker_nonsmoker_pairs}")

# ---------------------------------------------------------
# 5. Conditional probability and independence
# ---------------------------------------------------------
p_B_given_A = (A & B).sum() / A.sum()
p_A_given_B = (A & B).sum() / B.sum()

print(f"\nP(Obese | Smoker) = {p_B_given_A:.4f}")
print(f"P(Smoker | Obese) = {p_A_given_B:.4f}")

# Independence check: P(A ∩ B) == P(A) * P(B)?
product_indep = p_A * p_B
print(f"P(A) * P(B) = {product_indep:.4f}")
print(f"P(A ∩ B) = {p_A_and_B:.4f}")
is_independent = abs(p_A_and_B - product_indep) < 0.01
print("Approximately independent?" , is_independent)

# ---------------------------------------------------------
# 6. Bayes' theorem
#    P(Smoker | High charges)
# ---------------------------------------------------------
# H = Smoker (A), E = High charges (D)
p_D_given_A = (D & A).sum() / A.sum()
p_D_given_not_A = (D & (~A)).sum() / (~A).sum()

p_A_given_D_bayes = (p_D_given_A * p_A) / (
    p_D_given_A * p_A + p_D_given_not_A * p_not_A
)

print(f"\nP(High charges | Smoker) = {p_D_given_A:.4f}")
print(f"P(High charges | Not Smoker) = {p_D_given_not_A:.4f}")
print(f"P(Smoker | High charges) via Bayes = {p_A_given_D_bayes:.4f}")

# ---------------------------------------------------------
# 7. Phase 2 report
# ---------------------------------------------------------
report = f"""# Phase 2 Report — Correlation, Regression, and Probability Foundations

## 1. Covariance and Correlation
- Pair 1: `age` and `charges`
  - Sample covariance = {cov_xy:.4f}
  - Pearson correlation r = {corr_xy:.4f}
- Pair 2: `bmi` and `charges`
  - Sample covariance = {cov_bmi:.4f}
  - Pearson correlation r = {corr_bmi:.4f}

**Interpretation:** Positive covariance and positive correlation indicate that as age (or BMI) increases, insurance charges tend to increase. The relationship is weak-to-moderate for BMI and moderate for age.

## 2. Simple Least-Squares Linear Regression
Model: **charges = {b0:.2f} + {b1:.4f} × age**

{df_to_md(reg_table)}

**Interpretation:** For each additional year of age, predicted charges increase by about {b1:.2f} units, on average. The intercept {b0:.2f} is the predicted charge when age = 0 (mathematical baseline, not practically meaningful). R-squared = {r_squared:.4f}, meaning about {r_squared*100:.2f}% of variation in charges is explained by age alone.

Scatter plots saved:
- `phase2_scatter_regression_age_charges.png`
- `phase2_scatter_regression_bmi_charges.png`

## 3. Sample Space and Events
The sample space S consists of all {n} customer records in the dataset.
Relevant events:
- A = customer is a smoker
- B = customer has BMI >= 30 (obese)
- C = customer is from southeast region
- D = customer has charges above the mean

## 4. Probability Rules
- P(Smoker) = {p_A:.4f}
- P(Obese) = {p_B:.4f}
- P(Southeast) = {p_C:.4f}
- P(High charges) = {p_D:.4f}
- P(Smoker AND Obese) = {p_A_and_B:.4f}
- P(Smoker OR Obese) = {p_A_or_B:.4f}
- Complement rule: P(Not Smoker) = 1 - P(Smoker) = {p_not_A:.4f}
- Addition rule check: P(A U B) = P(A)+P(B)-P(A∩B) = {addition_check:.4f}

## 5. Counting Principles
- Possible profiles by sex (2) × smoker (2) × region (4) = {n_combinations_categories}
- Number of ways to choose 2 customers from {n}: C({n},2) = {n_choose_2}
- Number of smoker/non-smoker pairs = {n_smokers} × {n_non_smokers} = {n_smoker_nonsmoker_pairs}

## 6. Conditional Probability and Independence
- P(Obese | Smoker) = {p_B_given_A:.4f}
- P(Smoker | Obese) = {p_A_given_B:.4f}
- P(Smoker) × P(Obese) = {product_indep:.4f}
- P(Smoker AND Obese) = {p_A_and_B:.4f}

**Independence check:** P(A∩B) is close to P(A)P(B) if the difference is small. Here the two events are approximately {'independent' if is_independent else 'not independent'}.

## 7. Bayes' Theorem
Events:
- H = customer is a smoker
- E = customer has high charges (> mean)

Given:
- P(Smoker) = {p_A:.4f}
- P(High charges | Smoker) = {p_D_given_A:.4f}
- P(High charges | Not Smoker) = {p_D_given_not_A:.4f}

Bayes' result:
- P(Smoker | High charges) = {p_A_given_D_bayes:.4f}

**Interpretation:** Among high-charge customers, about {p_A_given_D_bayes*100:.2f}% are smokers according to Bayes' theorem.

## 8. Conclusion of Phase 2
Age has a positive linear relationship with charges. Probability rules and Bayes' theorem show that smoking is strongly associated with high insurance charges.
"""

(BASE_DIR / "Phase2_Report.md").write_text(report, encoding="utf-8")

print("\nPHASE 2 DONE.")
print("Created files inside:", BASE_DIR)
print("- Phase2_Report.md")
print("- phase2_regression_summary.csv")
print("- phase2_scatter_regression_age_charges.png")
print("- phase2_scatter_regression_bmi_charges.png")