import os
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

BASE_DIR = Path(__file__).resolve().parent
os.chdir(BASE_DIR)

print("STARTING PHASE 3...")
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
# 1. Discrete Random Variable: Smoker (Bernoulli & Binomial)
# ---------------------------------------------------------
is_smoker = (df["smoker"] == "yes").astype(int)
p_smoker = is_smoker.mean()

# Single trial (Bernoulli)
bern_mean = p_smoker
bern_var = p_smoker * (1 - p_smoker)

# Binomial: X = number of smokers in a random sample of n_trials = 10
n_trials = 10
binom_mean = n_trials * p_smoker
binom_var = n_trials * p_smoker * (1 - p_smoker)
binom_std = np.sqrt(binom_var)

p_x0 = stats.binom.pmf(0, n_trials, p_smoker)
p_x1 = stats.binom.pmf(1, n_trials, p_smoker)
p_x2 = stats.binom.pmf(2, n_trials, p_smoker)
p_x_ge3 = 1 - stats.binom.cdf(2, n_trials, p_smoker)

print(f"\n--- Discrete RV: Smoker (Bernoulli) ---")
print(f"p = P(Smoker) = {p_smoker:.4f}")
print(f"Bernoulli Mean = {bern_mean:.4f}, Variance = {bern_var:.4f}")

print(f"\n--- Discrete RV: X = Smokers in 10 customers (Binomial) ---")
print(f"X ~ Binomial(n={n_trials}, p={p_smoker:.4f})")
print(f"E(X) = {binom_mean:.4f}, Var(X) = {binom_var:.4f}, SD(X) = {binom_std:.4f}")
print(f"P(X = 0) = {p_x0:.4f}")
print(f"P(X = 1) = {p_x1:.4f}")
print(f"P(X = 2) = {p_x2:.4f}")
print(f"P(X >= 3) = {p_x_ge3:.4f}")

# Geometric distribution: number of trials until first smoker
geom_mean = 1 / p_smoker
geom_var = (1 - p_smoker) / (p_smoker ** 2)
p_first_smoker_on_3 = stats.geom.pmf(3, p_smoker)
print(f"\n--- Discrete RV: Trials until first smoker (Geometric) ---")
print(f"Mean = {geom_mean:.4f}, Variance = {geom_var:.4f}")
print(f"P(first smoker on trial 3) = {p_first_smoker_on_3:.4f}")

# Plot Binomial PMF
x_vals = np.arange(0, n_trials + 1)
pmf_vals = stats.binom.pmf(x_vals, n_trials, p_smoker)
plt.figure(figsize=(7, 4))
plt.bar(x_vals, pmf_vals, color="steelblue", edgecolor="black", alpha=0.8)
plt.title(f"Binomial Distribution PMF: X ~ Bin({n_trials}, {p_smoker:.2f})")
plt.xlabel("Number of Smokers (X)")
plt.ylabel("Probability")
plt.xticks(x_vals)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig(BASE_DIR / "phase3_binomial_pmf.png", dpi=150)
plt.close()

# ---------------------------------------------------------
# 2. Continuous Random Variable: Charges (Exponential)
# ---------------------------------------------------------
charges = df["charges"].astype(float)
mean_charges = charges.mean()
std_charges = charges.std()
lam = 1 / mean_charges  # rate parameter for Exponential

exp_mean = 1 / lam
exp_var = 1 / (lam ** 2)
p_charge_lt_10000_exp = stats.expon.cdf(10000, scale=mean_charges)
p_charge_gt_20000_exp = 1 - stats.expon.cdf(20000, scale=mean_charges)

print(f"\n--- Continuous RV: Charges modeled as Exponential ---")
print(f"Sample mean charges = {mean_charges:.2f}")
print(f"Rate lambda = {lam:.8f}")
print(f"Exponential Mean = {exp_mean:.2f}, Variance = {exp_var:.2f}")
print(f"P(Y <= 10000) approx = {p_charge_lt_10000_exp:.4f}")
print(f"P(Y > 20000) approx = {p_charge_gt_20000_exp:.4f}")

# ---------------------------------------------------------
# 3. Normal and Standard Normal Distribution (BMI)
# ---------------------------------------------------------
bmi = df["bmi"].astype(float)
bmi_mean = bmi.mean()
bmi_std = bmi.std(ddof=1)
bmi_var = bmi.var(ddof=1)

# BMI > 35 (high BMI) using Normal model
z_35 = (35 - bmi_mean) / bmi_std
p_bmi_gt_35_normal = 1 - stats.norm.cdf(z_35)
p_bmi_gt_35_empirical = (bmi > 35).mean()

# Standard normal interval probability
p_z_between = stats.norm.cdf(1.96) - stats.norm.cdf(-1.96)

print(f"\n--- Continuous RV: BMI modeled as Normal ---")
print(f"Mean BMI = {bmi_mean:.2f}, Variance = {bmi_var:.2f}, Std Dev = {bmi_std:.2f}")
print(f"For BMI = 35: z = {z_35:.4f}")
print(f"P(BMI > 35) under Normal approx = {p_bmi_gt_35_normal:.4f} (Empirical = {p_bmi_gt_35_empirical:.4f})")
print(f"P(-1.96 < Z < 1.96) = {p_z_between:.4f}")

# ---------------------------------------------------------
# 4. Central Limit Theorem (CLT) Demonstration
#    Raw charges is right-skewed. Take repeated samples of n=30.
# ---------------------------------------------------------
np.random.seed(42)
sample_size = 30
num_samples = 1000

sample_means = []
for _ in range(num_samples):
    sample = np.random.choice(charges, size=sample_size, replace=True)
    sample_means.append(sample.mean())

sample_means = np.array(sample_means)

clt_mean = sample_means.mean()
clt_std = sample_means.std(ddof=1)
theoretical_se = std_charges / np.sqrt(sample_size)

print(f"\n--- Central Limit Theorem Demonstration ---")
print(f"Population mean = {mean_charges:.2f}, Population SD = {std_charges:.2f}")
print(f"Sample size n = {sample_size}, Number of samples = {num_samples}")
print(f"Mean of sample means = {clt_mean:.2f}")
print(f"SD of sample means (observed) = {clt_std:.2f}")
print(f"Theoretical Standard Error = sigma/sqrt(n) = {theoretical_se:.2f}")

# Plot raw distribution vs sample means distribution
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

# Left: raw charges
axes[0].hist(charges, bins=30, color="skyblue", edgecolor="black", alpha=0.7)
axes[0].set_title("Population Distribution (Raw Charges)")
axes[0].set_xlabel("Charges")
axes[0].set_ylabel("Frequency")
axes[0].axvline(mean_charges, color="red", linestyle="--", label=f"Mean = {mean_charges:.0f}")
axes[0].legend()

# Right: sample means + normal curve
counts, bins, _ = axes[1].hist(sample_means, bins=30, density=True, color="lightgreen", edgecolor="black", alpha=0.7)
mu_sm = clt_mean
sd_sm = clt_std
x_axis = np.linspace(min(sample_means), max(sample_means), 200)
normal_pdf = stats.norm.pdf(x_axis, mu_sm, sd_sm)
axes[1].plot(x_axis, normal_pdf, color="darkblue", linewidth=2, label="Normal Curve")
axes[1].set_title(f"Sampling Distribution of Mean (n={sample_size}, 1000 samples)")
axes[1].set_xlabel("Sample Mean Charges")
axes[1].set_ylabel("Density")
axes[1].legend()

plt.tight_layout()
plt.savefig(BASE_DIR / "phase3_clt_demonstration.png", dpi=150)
plt.close()

# Save summary table
summary_rows = [
    {"Random Variable": "Smoker (Bernoulli)", "Distribution": "Bernoulli", "Expectation": round(bern_mean, 4), "Variance": round(bern_var, 4), "Probability Example": f"P(Smoker)={p_smoker:.4f}"},
    {"Random Variable": "Smokers in 10 (X)", "Distribution": f"Binomial(n=10, p={p_smoker:.4f})", "Expectation": round(binom_mean, 4), "Variance": round(binom_var, 4), "Probability Example": f"P(X>=3)={p_x_ge3:.4f}"},
    {"Random Variable": "Trials to first smoker", "Distribution": "Geometric", "Expectation": round(geom_mean, 4), "Variance": round(geom_var, 4), "Probability Example": f"P(T=3)={p_first_smoker_on_3:.4f}"},
    {"Random Variable": "Charges (Y)", "Distribution": f"Exponential(lambda={lam:.6f})", "Expectation": round(exp_mean, 2), "Variance": round(exp_var, 2), "Probability Example": f"P(Y>20000)={p_charge_gt_20000_exp:.4f}"},
    {"Random Variable": "BMI (W)", "Distribution": f"Normal(mu={bmi_mean:.2f}, sigma={bmi_std:.2f})", "Expectation": round(bmi_mean, 2), "Variance": round(bmi_var, 2), "Probability Example": f"P(W>35)={p_bmi_gt_35_normal:.4f}"},
]
summary_df = pd.DataFrame(summary_rows)
summary_df.to_csv(BASE_DIR / "phase3_distributions_summary.csv", index=False)

# ---------------------------------------------------------
# 5. Phase 3 Report
# ---------------------------------------------------------
report = f"""# Phase 3 Report — Random Variables and Probability Distributions

## 1. Discrete Random Variable and Distribution
### Bernoulli trial
A single customer is either a smoker or not:
- p = P(smoker) = {p_smoker:.4f}
- Expectation = p = {bern_mean:.4f}
- Variance = p(1-p) = {bern_var:.4f}

### Binomial distribution
Let X = number of smokers in a random sample of 10 customers.
- X ~ Binomial(n = {n_trials}, p = {p_smoker:.4f})
- E(X) = n*p = {binom_mean:.4f}
- Var(X) = n*p*(1-p) = {binom_var:.4f}
- SD(X) = {binom_std:.4f}
- P(X = 0) = {p_x0:.4f}
- P(X = 1) = {p_x1:.4f}
- P(X = 2) = {p_x2:.4f}
- P(X >= 3) = {p_x_ge3:.4f}

### Geometric distribution (extra context)
Let T = number of customers checked until the first smoker appears.
- P(success) = {p_smoker:.4f}
- Mean = 1/p = {geom_mean:.4f}
- Variance = (1-p)/p^2 = {geom_var:.4f}
- P(first smoker on 3rd trial) = {p_first_smoker_on_3:.4f}

Chart saved: `phase3_binomial_pmf.png`

## 2. Continuous Random Variable and Distribution
### Exponential distribution for Charges
Insurance charges are continuous, positive, and right-skewed, so Exponential is used as a simple continuous model.
- Sample mean = {mean_charges:.2f}
- Rate lambda = 1/mean = {lam:.8f}
- Expectation = 1/lambda = {exp_mean:.2f}
- Variance = 1/lambda^2 = {exp_var:.2f}
- P(Y <= 10000) approx = {p_charge_lt_10000_exp:.4f}
- P(Y > 20000) approx = {p_charge_gt_20000_exp:.4f}

### Normal distribution for BMI
BMI is symmetric and can be modeled as Normal.
- Mean = {bmi_mean:.2f}
- Variance = {bmi_var:.2f}
- Standard Deviation = {bmi_std:.2f}
- Model: W ~ Normal(mu = {bmi_mean:.2f}, sigma = {bmi_std:.2f})

## 3. Standard Normal Distribution
For BMI = 35:
- z = (35 - {bmi_mean:.2f}) / {bmi_std:.2f} = {z_35:.4f}
- P(BMI > 35) from Normal model = {p_bmi_gt_35_normal:.4f}
- Empirical P(BMI > 35) in data = {p_bmi_gt_35_empirical:.4f}
- Standard normal check: P(-1.96 < Z < 1.96) = {p_z_between:.4f}

## 4. Central Limit Theorem (CLT) Demonstration
- Raw charges are strongly right-skewed.
- We drew {num_samples} repeated random samples, each of size n = {sample_size}.
- Population mean = {mean_charges:.2f}, Population SD = {std_charges:.2f}
- Observed mean of sample means = {clt_mean:.2f}
- Observed SD of sample means = {clt_std:.2f}
- Theoretical standard error = sigma / sqrt(n) = {theoretical_se:.2f}

Chart saved: `phase3_clt_demonstration.png`

**Explanation:** Even though raw charges are skewed, the distribution of sample means becomes approximately normal and centered around the population mean. This confirms the Central Limit Theorem for sample size n = 30.

## 5. Summary Table
{df_to_md(summary_df)}
"""

(BASE_DIR / "Phase3_Report.md").write_text(report, encoding="utf-8")

print("\nPHASE 3 DONE.")
print("Created files inside:", BASE_DIR)
print("- Phase3_Report.md")
print("- phase3_distributions_summary.csv")
print("- phase3_binomial_pmf.png")
print("- phase3_clt_demonstration.png")