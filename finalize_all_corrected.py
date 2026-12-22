from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# =========================================================
# 1. CORRECTED MAIN TECHNICAL REPORT
# =========================================================
report = r"""# STA281 — Statistical Analysis and Probabilistic Modeling of a Real-World Dataset
## Final Technical Report (Corrected per STA281 OBE PDF)

**Program:** B.Sc. in Computer Science and Engineering (CSE)  
**Course:** STA281 — Statistical Methods & Probability  
**Course Teacher:** Shifat Ahmed  
**Semester:** Fall 2026  
**Dataset:** Medical Cost Personal Dataset (`insurance.csv`)

---

## 1. Research Question and Claim
**Research Question:** How do age, BMI, and smoking status relate to medical insurance charges, and is there a statistically significant difference in average charges between smokers and non-smokers?

**Claim:** Smokers have significantly higher average insurance charges than non-smokers, while age alone has only a weak positive linear effect on charges.

---

## 2. Dataset Description, Variable Classification, Citation, and Anonymization

- **Dataset name:** Medical Cost Personal Dataset (`insurance.csv`)
- **Source citation:** Kaggle / GitHub repository `stedy/Machine-Learning-with-R-datasets`  
  URL: https://raw.githubusercontent.com/stedy/Machine-Learning-with-R-datasets/master/insurance.csv
- **Population:** All health insurance customers represented by the dataset.
- **Sample size:** 1338 rows × 7 columns.
- **Experimental unit:** One individual insurance customer.
- **Data cleaning & anonymization:** No personally identifiable information (PII). Missing value count = 0 in all columns. No rows deleted. A z-score column was added for outlier detection.

### Variable Classification
- **Categorical variables (3):** `sex` (female/male), `smoker` (no/yes), `region` (northeast/northwest/southeast/southwest)
- **Quantitative variables (4):** `age` (years), `bmi` (body mass index), `children` (count), `charges` (medical cost)

---

## 3. Methodology and Assumptions (Why Methods Were Chosen)

1. **Descriptive statistics & charts:** Used frequency/relative-frequency tables, bar/pie charts for categorical variables; histogram, frequency polygon, ogive, and box plot for `charges` because charges are continuous and skewed.
2. **Correlation & simple linear regression:** Pearson correlation and least-squares regression between `age` and `charges` to test linear association.
   - Assumption: linear relationship, independent observations; R² = 0.0894 so age alone explains only ~8.94% of variation.
3. **Probability & Bayes' theorem:** Sample-space events A (smoker), B (BMI ≥ 30), C (southeast), D (charges > mean). Independence checked by comparing P(A∩B) with P(A)P(B).
4. **Distributions:**
   - Bernoulli/Binomial/Geometric for discrete smoker indicator (`p = 0.2048`).
   - Exponential as a simple continuous model for right-skewed positive charges (note: mean > std, so approximate only).
   - Normal model for BMI (skewness = 0.284, close to symmetric).
5. **CLT demonstration:** 1000 repeated samples of size n = 30 from `charges` (skewness = 1.516) to show sample means approach normality.
6. **Inference (α = 0.05):**
   - One-sample t-test for mean charges vs 12,000.
   - One-sample proportion z-test for smoker proportion vs 0.20.
   - Two-sample Welch t-tests (unequal variances assumed; valid due to large n and CLT) comparing smoker vs non-smoker charges and male vs female BMI.
   - Confidence intervals: t-interval for means, normal approximation for proportion.

---

## 4. Phase 1 — Descriptive Statistics and Visualization

### Frequency and Relative-Frequency Tables
- **Smoker:** No = 1064 (79.52%), Yes = 274 (20.48%)
- **Sex:** Female = 662 (49.48%), Male = 676 (50.52%)
- **Region:** Northeast = 324 (24.22%), Northwest = 325 (24.29%), Southeast = 364 (27.20%), Southwest = 325 (24.29%)

### Descriptive Statistics (All Quantitative Variables + Range)
| Variable | Count | Mean | Median | Mode | Variance | Std Dev | Range | Min | Q1 | Q3 | IQR | P10 | P90 | Max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| age | 1338 | 39.21 | 39.00 | 18.00 | 197.40 | 14.05 | 46.00 | 18.00 | 27.00 | 51.00 | 24.00 | 19.00 | 59.00 | 64.00 |
| bmi | 1338 | 30.66 | 30.40 | 32.30 | 37.19 | 6.10 | 37.17 | 15.96 | 26.30 | 34.69 | 8.40 | 22.99 | 38.62 | 53.13 |
| children | 1338 | 1.09 | 1.00 | 0.00 | 1.46 | 1.21 | 5.00 | 0.00 | 0.00 | 2.00 | 2.00 | 0.00 | 3.00 | 5.00 |
| charges | 1338 | 13270.42 | 9382.03 | 1639.56 | 146652372.15 | 12110.01 | 62648.56 | 1121.87 | 4740.29 | 16639.91 | 11899.63 | 2346.53 | 34831.72 | 63770.43 |

### Five-Number Summary for Charges
Min = 1121.87, Q1 = 4740.29, Median = 9382.03, Q3 = 16639.91, Max = 63770.43

### Z-Scores
Mean charges = 13270.42, SD = 12110.01; customers with |z| > 2: **107**.

### Phase 1 Charts (saved in project folder)
- `phase1_bar_smoker.png`, `phase1_pie_sex.png`
- `phase1_histogram_charges.png`, `phase1_freq_polygon_charges.png`, `phase1_ogive_charges.png`
- `phase1_boxplot_charges.png`, `phase1_boxplot_charges_by_smoker.png`

### Phase 1 Interpretation
Charges are right-skewed (mean 13270.42 > median 9382.03; skewness = 1.516) with 107 outliers. Smokers make up 20.48% of the sample. Box plot shows smokers have much higher charges.

---

## 5. Phase 2 — Correlation, Regression, and Probability Foundations

### Covariance and Correlation
- `age` & `charges`: Covariance = 50874.8023, r = 0.2990 (weak positive)
- `bmi` & `charges`: Covariance = 14647.3044, r = 0.1983 (very weak positive)

### Simple Least-Squares Regression
`charges = 3165.89 + 257.7226 × age`
- R² = 0.0894 (age explains ~8.94% of charges variation).
- Slope interpretation: each extra year of age adds ~257.72 predicted charge. Intercept 3165.89 is outside observed age range (18–64) and only a mathematical baseline.
- Charts: `phase2_scatter_regression_age_charges.png`, `phase2_scatter_regression_bmi_charges.png`

### Sample Space, Events, and Probability Rules
- P(Smoker) = 0.2048
- P(BMI ≥ 30) = 0.5284
- P(Southeast) = 0.2720
- P(High charges > mean) = 0.3139
- P(Smoker AND BMI ≥ 30) = 0.1084
- P(Smoker OR BMI ≥ 30) = 0.6248
- P(Not Smoker) = 0.7952
- Addition rule check: 0.2048 + 0.5284 − 0.1084 = 0.6248

### Counting Principles
- Sex × Smoker × Region profiles = 2 × 2 × 4 = 16
- Ways to pick 2 customers from 1338: C(1338, 2) = 894453
- Smoker × non-smoker pairs = 274 × 1064 = 291536

### Conditional Probability & Independence
- P(BMI ≥ 30 | Smoker) = 0.5292
- P(Smoker | BMI ≥ 30) = 0.2051
- P(Smoker) × P(BMI ≥ 30) = 0.1082 vs P(Smoker AND BMI ≥ 30) = 0.1084 → approximately independent in this dataset.

### Bayes' Theorem
- P(High charges | Smoker) = 0.9964
- P(High charges | Not Smoker) = 0.1382
- **P(Smoker | High charges) = 0.6500** (~65% of high-charge customers are smokers)

---

## 6. Phase 3 — Random Variables and Probability Distributions

### Discrete — Bernoulli (Smoker)
p = 0.2048, Mean = 0.2048, Variance = 0.1628

### Discrete — Binomial (Smokers in 10 customers)
X ~ Binomial(n = 10, p = 0.2048)
- E(X) = 2.0478, Var(X) = 1.6285, SD = 1.2761
- P(X = 0) = 0.1011, P(X = 1) = 0.2604, P(X = 2) = 0.3018, P(X ≥ 3) = 0.3367
- Chart: `phase3_binomial_pmf.png`

### Discrete — Geometric (Trials until first smoker)
Mean = 4.8832, Variance = 18.9625, P(first smoker on 3rd trial) = 0.1295

### Continuous — Exponential (Charges approximation)
Mean = 13270.42, λ = 0.00007536, Variance = 176104107.10
P(Y ≤ 10000) ≈ 0.5293, P(Y > 20000) ≈ 0.2215

### Continuous — Normal (BMI)
Mean = 30.66, SD = 6.10, Variance = 37.19
For BMI = 35: z = 0.7111; model P(BMI > 35) = 0.2385 vs empirical 0.2362 (close agreement)
Standard normal check: P(-1.96 < Z < 1.96) = 0.9500

### Central Limit Theorem Demonstration
1000 repeated samples of size n = 30:
- Population mean = 13270.42, population SD = 12110.01
- Observed mean of sample means = 13316.16
- Observed SD of sample means = 2249.24 vs theoretical SE = σ/√30 = 2210.98
- Explanation: raw charges are right-skewed, but sample means form an approximately normal distribution centered near the population mean.
- Chart: `phase3_clt_demonstration.png`

---

## 7. Phase 4 — Estimation, Confidence Intervals, and Hypothesis Testing

### Point Estimates and 95% Confidence Intervals
- **Mean charges:** 13270.42, SE = 331.07, 95% CI = **(12620.95, 13919.89)**
- **Mean BMI:** 30.66, SE = 0.1667, 95% CI = **(30.34, 30.99)**
- **Smoker proportion:** 0.2048, SE = 0.0110, 95% CI = **(0.1832, 0.2264)**
- Chart: `phase4_confidence_intervals.png`

### Hypothesis Tests (α = 0.05)
1. **One-sample t-test — Mean charges vs 12000**
   - H0: μ = 12000; H1: μ ≠ 12000
   - t = 3.8374, p = 0.0001 → **Reject H0** (mean charges differ from 12,000)
2. **One-sample proportion z-test — Smoker vs 0.20**
   - H0: p = 0.20; H1: p ≠ 0.20
   - z = 0.4374, p = 0.6618 → **Fail to reject H0** (consistent with 20%)
3. **Two-sample Welch t-test — Charges (Smoker vs Non-smoker)**
   - H0: μ_smoker = μ_nonsmoker
   - Mean smoker = 32050.23, Mean non-smoker = 8434.27
   - t = 32.7519, **p < 0.0001** → **Reject H0**
4. **Two-sample Welch t-test — BMI (Male vs Female)**
   - H0: μ_male = μ_female
   - Mean male = 30.94, Mean female = 30.38
   - t = 1.6970, p = 0.0899 → **Fail to reject H0**
- Chart: `phase4_two_sample_boxplot.png`

---

## 8. Non-Technical Executive Summary (For Decision-Makers)
- Total customers: **1,338**; smokers: **20.48%** (274 people); average charge: **13,270.42**
- Non-smoker average charge: **8,434.27** vs Smoker average charge: **32,050.23**
- Smokers cost on average **+23,615.96 more (+280.0% higher)**
- **Recommendation:** Smoking status is the strongest cost driver in this dataset. Age alone explains only 8.94% of cost variation, so pricing or health programs should target smoking cessation and combine multiple risk factors. Region differences are smaller (southeast highest at 14,735.41 vs northwest lowest at 12,417.58).

---

## 9. Kaggle-Style EDA Summary
- Skewness: age 0.056, bmi 0.284, children 0.938, charges 1.516
- Correlation matrix: age–charges 0.299, bmi–charges 0.198, children–charges 0.068
- Group means by smoker: no 8434.27, yes 32050.23
- Group means by sex: female 12569.58, male 13956.75
- Group means by region: northeast 13406.38, northwest 12417.58, southeast 14735.41, southwest 12346.94
- Charts: `kaggle_style_correlation_heatmap.png`, `kaggle_style_group_comparison.png`
- Report: `Insurance_Kaggle_Style_Report.md`

---

## 10. Integrated Interpretation, Limitations, and Practical Implications

### Integrated Interpretation
- Phase 1 showed right-skewed charges with 107 high-cost outliers and 20.48% smokers.
- Phase 2 showed weak linear correlation of age with charges (r = 0.299) and regression R² = 0.0894; Bayes' theorem gave P(Smoker | High charges) = 0.65.
- Phase 3 validated binomial/normal/CLT behavior (SE theoretical 2210.98 vs observed 2249.24).
- Phase 4 proved smokers have far higher charges (t = 32.7519, p < 0.0001), while smoker share matches 20% and male/female BMI difference is not significant (p = 0.0899).

### Limitations
- Observational dataset → cannot establish causation (e.g., smoking causes charges, but other health variables may also matter).
- Right-skewed charges → normal-based intervals and tests rely on large sample size (CLT n = 1338).
- Exponential distribution is only an approximate model for charges.
- Regression used age alone; R² is low, so multiple regression with smoker/BMI would be better.

### Practical Implications
- Insurers and policymakers should treat smoking status as a primary cost factor.
- Health programs targeting the ~20% smoker segment could reduce high-cost claims.
- Age alone is insufficient for pricing decisions.

### Conclusion
The statistical investigation supports the claim that smokers have significantly higher average insurance charges (32,050.23 vs 8,434.27, p < 0.0001). All four phases—descriptive statistics, probability/Bayes, distributions/CLT, and estimation/hypothesis testing—lead to consistent evidence-based conclusions.

---

## 11. Group Contribution Statement
> Replace bracketed text with real group member names and IDs before submission.

- **[Member 1 Name, ID]:** Dataset selection, variable classification, Phase 1 descriptive statistics and charts, report formatting.
- **[Member 2 Name, ID]:** Phase 2 correlation, regression, probability rules, counting principles, conditional probability and Bayes' theorem.
- **[Member 3 Name, ID]:** Phase 3 random variables, Binomial/Geometric/Exponential/Normal calculations, CLT demonstration.
- **[Member 4 Name, ID]:** Phase 4 confidence intervals, hypothesis tests, executive summary, presentation slides, viva preparation.

---

## 12. Computational Files Retained
- Python scripts: `phase1.py`, `phase2.py`, `phase3.py`, `phase4.py`, `kaggle_style_insurance.py`, `executive_style_insurance.py`
- Dataset: `insurance.csv`
- Reports: `STA281_Actual_Project_Technical_Report.md`, `Phase1_Report.md` to `Phase4_Report.md`, `Executive_Summary_Insurance.md`, `Insurance_Kaggle_Style_Report.md`
- Presentation: `STA281_Presentation_12_Slides.html` (10–12 slide deliverable)
- CSV outputs and PNG charts saved in the same folder.
"""

(BASE_DIR / "STA281_Actual_Project_Technical_Report.md").write_text(report, encoding="utf-8")
print("Corrected main report saved: STA281_Actual_Project_Technical_Report.md")

# =========================================================
# 2. ACTUAL 10–12 SLIDE PRESENTATION DELIVERABLE
# =========================================================
slides = [
    ("Slide 1: Title", "Statistical Analysis and Probabilistic Modeling of a Real-World Dataset<br>Dataset: Medical Cost Personal Dataset (Insurance)<br>STA281 — Fall 2026<br>Group Members: [Add Names & IDs]"),
    ("Slide 2: Problem & Research Question", "How do age, BMI, and smoking status relate to insurance charges?<br>Claim: Smokers have significantly higher charges than non-smokers."),
    ("Slide 3: Dataset & Variables", "1338 customers × 7 columns, 0 missing values<br>Categorical: sex, smoker, region<br>Quantitative: age, bmi, children, charges<br>Source: Kaggle/GitHub stedy insurance.csv (no PII)"),
    ("Slide 4: Phase 1 — Descriptive Summary", "Smokers: 20.48% (274), Non-smokers: 79.52% (1064)<br>Charges mean = 13,270.42, median = 9,382.03, SD = 12,110.01<br>Skewness = 1.516 (right-skewed); 107 outliers (|z| > 2)"),
    ("Slide 5: Phase 1 — Charts", "Bar chart: Smoker frequency<br>Pie chart: Sex distribution<br>Histogram + Frequency polygon + Ogive: Charges<br>Box plots show clear smoker vs non-smoker cost gap"),
    ("Slide 6: Phase 2 — Correlation & Regression", "Age vs Charges: r = 0.2990 (weak positive)<br>BMI vs Charges: r = 0.1983<br>Regression: charges = 3165.89 + 257.72 × age<br>R² = 0.0894 (age explains only 8.94% of variation)"),
    ("Slide 7: Phase 2 — Probability & Bayes", "P(Smoker) = 0.2048, P(BMI≥30) = 0.5284, P(High charges) = 0.3139<br>P(Smoker ∩ BMI≥30) ≈ P(Smoker)×P(BMI≥30) (approx independent)<br>Bayes: P(Smoker | High charges) = 0.6500 (65% of high-cost customers are smokers)"),
    ("Slide 8: Phase 3 — Distributions", "Binomial (n=10, p=0.2048): E(X)=2.05, P(X≥3)=0.3367<br>Geometric: mean trials to first smoker = 4.88<br>Exponential (charges): P(Y≤10000)≈0.5293<br>Normal (BMI): mean 30.66, SD 6.10; P(BMI>35)=0.2385 vs empirical 0.2362"),
    ("Slide 9: Phase 3 — CLT", "1000 samples of n=30 from skewed charges<br>Mean of sample means = 13,316.16 (population mean 13,270.42)<br>Observed SE = 2249.24 vs theoretical σ/√n = 2210.98<br>Sample means become approximately normal (CLT verified)"),
    ("Slide 10: Phase 4 — CIs & Tests", "95% CI mean charges: (12620.95, 13919.89)<br>95% CI smoker proportion: (0.1832, 0.2264)<br>One-sample t (charges vs 12000): t=3.8374, p=0.0001 → Reject H0<br>Proportion test (smoker vs 0.20): z=0.4374, p=0.6618 → Fail to reject H0"),
    ("Slide 11: Phase 4 — Key Finding", "Smoker mean charges = 32,050.23 vs Non-smoker = 8,434.27<br>Welch t = 32.7519, p < 0.0001 → Reject H0<br>Smokers pay +23,615.96 (+280%) more on average<br>Male vs Female BMI: t=1.6970, p=0.0899 → no significant difference"),
    ("Slide 12: Recommendations & Conclusion", "Smoking status is the strongest cost driver<br>Age alone is weak (R²=8.94%) — use multiple factors<br>Target smoking-cessation programs for ~20% smoker segment<br>Limitations: observational data (no causation), skewed charges, single-variable regression<br>Thank you — Questions / Viva")
]

html_slides = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>STA281 12-Slide Presentation</title>
<style>
.slide { border: 2px solid #1a3c6e; border-radius: 8px; padding: 24px; margin: 24px auto; max-width: 900px; page-break-after: always; background: #fafcff; font-family: Arial; }
.slide h2 { color: #1a3c6e; margin-top: 0; }
.slide p { font-size: 18px; line-height: 1.6; }
</style></head><body>
"""
for title, body in slides:
    html_slides += f'<div class="slide"><h2>{title}</h2><p>{body}</p></div>\n'
html_slides += "</body></html>"

(BASE_DIR / "STA281_Presentation_12_Slides.html").write_text(html_slides, encoding="utf-8")
print("Presentation saved: STA281_Presentation_12_Slides.html (12 slides, print to PDF or present directly)")
print("Open HTML in Chrome, press Ctrl+P -> Save as PDF if needed.")