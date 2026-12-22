import os
from pathlib import Path
from math import sqrt

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

BASE_DIR = Path(__file__).resolve().parent
os.chdir(BASE_DIR)

print("STARTING PHASE 4...")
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

alpha = 0.05
confidence = 1 - alpha

# ---------------------------------------------------------
# 1. Point estimates and Confidence Intervals
# ---------------------------------------------------------
charges = df["charges"].astype(float)
bmi = df["bmi"].astype(float)
age = df["age"].astype(float)
is_smoker = (df["smoker"] == "yes").astype(int)

# Mean charges
mean_charges = charges.mean()
std_charges = charges.std(ddof=1)
se_charges = std_charges / sqrt(n)
t_crit = stats.t.ppf(1 - alpha / 2, df=n - 1)
ci_charges = (mean_charges - t_crit * se_charges, mean_charges + t_crit * se_charges)

# Mean BMI
mean_bmi = bmi.mean()
std_bmi = bmi.std(ddof=1)
se_bmi = std_bmi / sqrt(n)
ci_bmi = (mean_bmi - t_crit * se_bmi, mean_bmi + t_crit * se_bmi)

# Proportion of smokers
p_hat = is_smoker.mean()
se_p = sqrt(p_hat * (1 - p_hat) / n)
z_crit = stats.norm.ppf(1 - alpha / 2)
ci_p = (p_hat - z_crit * se_p, p_hat + z_crit * se_p)

print("\n--- Point Estimates and 95% Confidence Intervals ---")
print(f"Mean charges: estimate = {mean_charges:.2f}, SE = {se_charges:.2f}, 95% CI = ({ci_charges[0]:.2f}, {ci_charges[1]:.2f})")
print(f"Mean BMI: estimate = {mean_bmi:.2f}, SE = {se_bmi:.4f}, 95% CI = ({ci_bmi[0]:.2f}, {ci_bmi[1]:.2f})")
print(f"Smoker proportion: estimate = {p_hat:.4f}, SE = {se_p:.4f}, 95% CI = ({ci_p[0]:.4f}, {ci_p[1]:.4f})")

# ---------------------------------------------------------
# 2. One-sample t-test for mean charges
#    H0: mu_charges = 12000
#    H1: mu_charges != 12000
# ---------------------------------------------------------
mu0 = 12000
t_stat_1, p_val_1 = stats.ttest_1samp(charges, popmean=mu0)
print(f"\n--- One-sample t-test: Mean Charges ---")
print(f"H0: mu = {mu0}, H1: mu != {mu0}, alpha = {alpha}")
print(f"t = {t_stat_1:.4f}, p-value = {p_val_1:.4f}")
print("Decision:", "Reject H0" if p_val_1 < alpha else "Fail to reject H0")

# ---------------------------------------------------------
# 3. One-sample proportion z-test
#    H0: p_smoker = 0.20
#    H1: p_smoker != 0.20
# ---------------------------------------------------------
p0 = 0.20
z_stat_prop = (p_hat - p0) / sqrt(p0 * (1 - p0) / n)
p_val_prop = 2 * (1 - stats.norm.cdf(abs(z_stat_prop)))
print(f"\n--- One-sample Proportion Test: Smoker ---")
print(f"H0: p = {p0}, H1: p != {p0}, alpha = {alpha}")
print(f"z = {z_stat_prop:.4f}, p-value = {p_val_prop:.4f}")
print("Decision:", "Reject H0" if p_val_prop < alpha else "Fail to reject H0")

# ---------------------------------------------------------
# 4. Two-sample t-test (Welch): Charges by Smoker
#    H0: mu_smoker = mu_nonsmoker
#    H1: mu_smoker != mu_nonsmoker
# ---------------------------------------------------------
charges_smoker = charges[df["smoker"] == "yes"]
charges_nonsmoker = charges[df["smoker"] == "no"]

t_stat_2, p_val_2 = stats.ttest_ind(charges_smoker, charges_nonsmoker, equal_var=False)
print(f"\n--- Two-sample Welch t-test: Charges (Smoker vs Non-smoker) ---")
print(f"Mean smoker = {charges_smoker.mean():.2f}, Mean non-smoker = {charges_nonsmoker.mean():.2f}")
print(f"t = {t_stat_2:.4f}, p-value = {p_val_2:.8f}")
print("Decision:", "Reject H0" if p_val_2 < alpha else "Fail to reject H0")

# ---------------------------------------------------------
# 5. Two-sample t-test: BMI (Male vs Female)
# ---------------------------------------------------------
bmi_male = bmi[df["sex"] == "male"]
bmi_female = bmi[df["sex"] == "female"]
t_stat_3, p_val_3 = stats.ttest_ind(bmi_male, bmi_female, equal_var=False)
print(f"\n--- Two-sample Welch t-test: BMI (Male vs Female) ---")
print(f"Mean male = {bmi_male.mean():.2f}, Mean female = {bmi_female.mean():.2f}")
print(f"t = {t_stat_3:.4f}, p-value = {p_val_3:.4f}")
print("Decision:", "Reject H0" if p_val_3 < alpha else "Fail to reject H0")

# ---------------------------------------------------------
# 6. Save summary CSV
# ---------------------------------------------------------
test_rows = [
    {
        "Test": "One-sample t-test (Charges vs 12000)",
        "Null Hypothesis": "mu = 12000",
        "Test Statistic": round(t_stat_1, 4),
        "p-value": round(p_val_1, 6),
        "Decision (alpha=0.05)": "Reject H0" if p_val_1 < alpha else "Fail to reject H0"
    },
    {
        "Test": "One-sample proportion z-test (Smoker vs 0.20)",
        "Null Hypothesis": "p = 0.20",
        "Test Statistic": round(z_stat_prop, 4),
        "p-value": round(p_val_prop, 6),
        "Decision (alpha=0.05)": "Reject H0" if p_val_prop < alpha else "Fail to reject H0"
    },
    {
        "Test": "Two-sample Welch t-test (Charges Smoker vs Non-smoker)",
        "Null Hypothesis": "mu_smoker = mu_nonsmoker",
        "Test Statistic": round(t_stat_2, 4),
        "p-value": round(p_val_2, 8),
        "Decision (alpha=0.05)": "Reject H0" if p_val_2 < alpha else "Fail to reject H0"
    },
    {
        "Test": "Two-sample Welch t-test (BMI Male vs Female)",
        "Null Hypothesis": "mu_male = mu_female",
        "Test Statistic": round(t_stat_3, 4),
        "p-value": round(p_val_3, 6),
        "Decision (alpha=0.05)": "Reject H0" if p_val_3 < alpha else "Fail to reject H0"
    },
]
tests_df = pd.DataFrame(test_rows)
tests_df.to_csv(BASE_DIR / "phase4_estimation_tests.csv", index=False)

# ---------------------------------------------------------
# 7. Charts
# ---------------------------------------------------------
# Chart 1: 95% CI plot for mean charges, BMI, smoker proportion (as simple error bars)
fig, axes = plt.subplots(1, 3, figsize=(14, 4.5))

# Charges CI
axes[0].errorbar([0], [mean_charges], yerr=[t_crit * se_charges], fmt="o", color="steelblue", capsize=8)
axes[0].set_title("95% CI for Mean Charges")
axes[0].set_ylabel("Charges")
axes[0].set_xticks([])
axes[0].grid(axis="y", alpha=0.3)

# BMI CI
axes[1].errorbar([0], [mean_bmi], yerr=[t_crit * se_bmi], fmt="o", color="green", capsize=8)
axes[1].set_title("95% CI for Mean BMI")
axes[1].set_ylabel("BMI")
axes[1].set_xticks([])
axes[1].grid(axis="y", alpha=0.3)

# Smoker proportion CI
axes[2].errorbar([0], [p_hat], yerr=[z_crit * se_p], fmt="o", color="tomato", capsize=8)
axes[2].set_title("95% CI for Smoker Proportion")
axes[2].set_ylabel("Proportion")
axes[2].set_xticks([])
axes[2].grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig(BASE_DIR / "phase4_confidence_intervals.png", dpi=150)
plt.close()

# Chart 2: Two-sample comparison boxplot (Charges by Smoker)
plt.figure(figsize=(8, 5))
data_to_plot = [charges_nonsmoker, charges_smoker]
plt.boxplot(data_to_plot, tick_labels=["Non-smoker", "Smoker"], patch_artist=True,
            boxprops=dict(facecolor="lightblue"))
plt.title("Charges Comparison: Smoker vs Non-smoker")
plt.ylabel("Charges")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig(BASE_DIR / "phase4_two_sample_boxplot.png", dpi=150)
plt.close()

# ---------------------------------------------------------
# 8. Integrated Phase 4 Report
# ---------------------------------------------------------
report = f"""# Phase 4 Report — Estimation, Confidence Intervals, Hypothesis Testing, and Interpretation

## 1. Point Estimates and 95% Confidence Intervals
- **Mean charges:** point estimate = {mean_charges:.2f}, SE = {se_charges:.2f}, 95% CI = ({ci_charges[0]:.2f}, {ci_charges[1]:.2f})
- **Mean BMI:** point estimate = {mean_bmi:.2f}, SE = {se_bmi:.4f}, 95% CI = ({ci_bmi[0]:.2f}, {ci_bmi[1]:.2f})
- **Smoker proportion:** point estimate = {p_hat:.4f}, SE = {se_p:.4f}, 95% CI = ({ci_p[0]:.4f}, {ci_p[1]:.4f})

**Interpretation:** We are 95% confident that the true population mean insurance charge lies between {ci_charges[0]:.2f} and {ci_charges[1]:.2f}. Similarly for BMI and smoker proportion.

## 2. Hypothesis Tests (alpha = 0.05)

### 2.1 One-sample t-test — Mean Charges
- H0: mu_charges = 12000
- H1: mu_charges != 12000
- Test statistic t = {t_stat_1:.4f}
- p-value = {p_val_1:.6f}
- Decision: **{'Reject H0' if p_val_1 < alpha else 'Fail to reject H0'}**
- Context: Based on the sample, the average charge differs from 12,000 at the 5% significance level.

### 2.2 One-sample proportion z-test — Smoker Proportion
- H0: p = 0.20
- H1: p != 0.20
- Test statistic z = {z_stat_prop:.4f}
- p-value = {p_val_prop:.6f}
- Decision: **{'Reject H0' if p_val_prop < alpha else 'Fail to reject H0'}**
- Context: The sample smoker proportion ({p_hat:.4f}) is close to 0.20; based on the p-value we make the decision above.

### 2.3 Two-sample Welch t-test — Charges (Smoker vs Non-smoker)
- H0: mu_smoker = mu_nonsmoker
- H1: mu_smoker != mu_nonsmoker
- Mean smoker = {charges_smoker.mean():.2f}, Mean non-smoker = {charges_nonsmoker.mean():.2f}
- Test statistic t = {t_stat_2:.4f}
- p-value = {p_val_2:.8f}
- Decision: **{'Reject H0' if p_val_2 < alpha else 'Fail to reject H0'}**
- Context: There is very strong statistical evidence that smokers have different average charges from non-smokers.

### 2.4 Two-sample Welch t-test — BMI (Male vs Female)
- H0: mu_male = mu_female
- H1: mu_male != mu_female
- Mean male = {bmi_male.mean():.2f}, Mean female = {bmi_female.mean():.2f}
- Test statistic t = {t_stat_3:.4f}
- p-value = {p_val_3:.6f}
- Decision: **{'Reject H0' if p_val_3 < alpha else 'Fail to reject H0'}**
- Context: No significant difference between male and female average BMI if p-value >= 0.05.

## 3. Integrated Interpretation (Phases 1–4)
- **Phase 1 (Descriptive):** Charges are right-skewed with mean {mean_charges:.2f}, median 9382.03, and high variability. Smokers are ~20.5% of the sample. Z-score analysis found 107 high-charge outliers.
- **Phase 2 (Correlation/Regression/Probability):** Age has a positive but weak linear relationship with charges (r = 0.2990, R² = 0.0894). Bayes' theorem showed ~65% of high-charge customers are smokers.
- **Phase 3 (Distributions/CLT):** Binomial model for smoker counts and Exponential/Normal approximations were demonstrated. CLT with n = 30 confirmed sample means approach normality around the population mean.
- **Phase 4 (Inference):** Confidence intervals and hypothesis tests show statistically significant difference in mean charges between smokers and non-smokers, supporting the practical observation that smoking is strongly associated with higher insurance costs.

## 4. Limitations
- The dataset is observational (not an experiment), so we cannot claim causation.
- The sample may not represent all real-world insurance populations.
- Charges are right-skewed, so normal-based confidence intervals for charges are approximate; a larger sample or transformation would improve accuracy.
- Regression with age alone has low R², so other variables (smoker, BMI, region) are needed for a better model.

## 5. Practical Implications
- Decision-makers should not rely on age alone to predict insurance cost; smoking status is a major factor.
- Confidence intervals help insurers and customers understand the uncertainty around average charges.
- Hypothesis testing gives objective evidence to support pricing and health-policy decisions.

## 6. Summary Table
{df_to_md(tests_df)}

Charts saved:
- `phase4_confidence_intervals.png`
- `phase4_two_sample_boxplot.png`
"""

(BASE_DIR / "Phase4_Report.md").write_text(report, encoding="utf-8")

print("\nPHASE 4 DONE.")
print("Created files inside:", BASE_DIR)
print("- Phase4_Report.md")
print("- phase4_estimation_tests.csv")
print("- phase4_confidence_intervals.png")
print("- phase4_two_sample_boxplot.png")