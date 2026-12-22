from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

report = r"""# STA281 — Statistical Analysis and Probabilistic Modeling of a Real-World Dataset
## Final Technical Report (Actual Project)

**Department:** Computer Science and Engineering (CSE)  
**Course:** STA281 — Statistical Methods & Probability  
**Project:** Medical Cost Personal Dataset (Insurance)  
**Course Teacher:** Shifat Ahmed  
**Semester:** Fall 2026

---

## 1. Research Question and Claim

**Research Question:**  
How do age, BMI, and smoking sSTA281_Actual_Project_Technical_Report.mdtatus relate to medical insurance charges, and is there a statistically significant difference in average charges between smokers and non-smokers?

**Claim:**  
Smokers have significantly higher average insurance charges than non-smokers, while age has only a weak-to-moderate positive linear effect on charges.

---

## 2. Dataset Description and Source Citation

- **Dataset name:** Medical Cost Personal Dataset (`insurance.csv`)
- **Source:** Kaggle / GitHub (`stedy/Machine-Learning-with-R-datasets`)
- **URL:** https://raw.githubusercontent.com/stedy/Machine-Learning-with-R-datasets/master/insurance.csv
- **Sample size:** 1338 rows, 7 columns
- **Missing values:** 0 in all columns
- **Population:** All health insurance customers represented by the dataset.
- **Sample:** The 1338 individual customer records in `insurance.csv`.
- **Experimental unit:** One individual insurance customer.

### Variable Classification
- **Categorical variables:** `sex` (female/male), `smoker` (no/yes), `region` (northeast/northwest/southeast/southwest)
- **Quantitative variables:** `age` (years), `bmi` (body mass index), `children` (count), `charges` (medical cost)

### Data Cleaning and Anonymization Statement
No personally identifiable information is present in the dataset. Missing value check confirmed 0 missing entries. No rows were removed. A z-score column was added for charges to identify outliers.

---

## 3. Phase 1 — Descriptive Statistics and Visualization

### Frequency Tables
- **Smoker:** No = 1064 (79.52%), Yes = 274 (20.48%)
- **Sex:** Female = 662 (49.48%), Male = 676 (50.52%)
- **Region:** Northeast = 324 (24.22%), Northwest = 325 (24.29%), Southeast = 364 (27.20%), Southwest = 325 (24.29%)

### Descriptive Statistics
| Variable | Mean | Median | Mode | Variance | Std Dev | Min | Q1 | Q3 | IQR | Max |
|---|---|---|---|---|---|---|---|---|---|---|
| age | 39.21 | 39.00 | 18.00 | 197.40 | 14.05 | 18 | 27 | 51 | 24 | 64 |
| bmi | 30.66 | 30.40 | 32.30 | 37.19 | 6.10 | 15.96 | 26.30 | 34.69 | 8.40 | 53.13 |
| charges | 13270.42 | 9382.03 | 1639.56 | 146652372.15 | 12110.01 | 1121.87 | 4740.29 | 16639.91 | 11899.63 | 63770.43 |

### Five-Number Summary for Charges
Min = 1121.87, Q1 = 4740.29, Median = 9382.03, Q3 = 16639.91, Max = 63770.43

### Z-Scores
- Mean charges = 13270.42, Std Dev = 12110.01
- Values with |z-score| > 2: **107**

### Charts
- Bar chart (Smoker):
![Bar chart Smoker](phase1_bar_smoker.png)
- Pie chart (Sex):
![Pie chart Sex](phase1_pie_sex.png)
- Histogram (Charges):
![Histogram Charges](phase1_histogram_charges.png)
- Frequency polygon (Charges):
![Frequency Polygon Charges](phase1_freq_polygon_charges.png)
- Ogive (Charges):
![Ogive Charges](phase1_ogive_charges.png)
- Box plot (Charges):
![Boxplot Charges](phase1_boxplot_charges.png)
- Box plot (Charges by Smoker):
![Boxplot Charges by Smoker](phase1_boxplot_charges_by_smoker.png)

### Phase 1 Interpretation
Most customers are non-smokers (79.52%). Charges are right-skewed because the mean (13270.42) is much larger than the median (9382.03). There are 107 high-charge outliers. The box plot shows smokers clearly have much higher charges than non-smokers.

---

## 4. Phase 2 — Correlation, Regression, and Probability

### Covariance and Correlation
- Age and charges: Covariance = 50874.8023, Correlation r = 0.2990 (weak positive)
- BMI and charges: Covariance = 14647.3044, Correlation r = 0.1983 (very weak positive)

### Simple Linear Regression
- Model: `charges = 3165.89 + 257.7226 * age`
- R-squared = 0.0894 (age explains only about 8.94% of variation in charges)

![Scatter Regression Age Charges](phase2_scatter_regression_age_charges.png)
![Scatter Regression BMI Charges](phase2_scatter_regression_bmi_charges.png)

### Probability Rules and Events
- P(Smoker) = 0.2048
- P(BMI >= 30) = 0.5284
- P(Southeast) = 0.2720
- P(High charges > mean) = 0.3139
- P(Smoker AND Obese) = 0.1084
- P(Smoker OR Obese) = 0.6248
- P(Not Smoker) = 0.7952

### Counting Principles
- Possible profiles (sex 2 × smoker 2 × region 4) = 16
- Ways to choose 2 customers from 1338: C(1338, 2) = 894453
- Smoker × non-smoker pairs = 274 × 1064 = 291536

### Conditional Probability and Independence
- P(Obese | Smoker) = 0.5292
- P(Smoker | Obese) = 0.2051
- P(Smoker) × P(Obese) = 0.1082 vs P(Smoker AND Obese) = 0.1084
- Approx independent = True (difference is very small)

### Bayes' Theorem
- P(High charges | Smoker) = 0.9964
- P(High charges | Not Smoker) = 0.1382
- P(Smoker | High charges) = **0.6500** (about 65% of high-charge customers are smokers)

---

## 5. Phase 3 — Random Variables and Probability Distributions

### Bernoulli (Smoker)
- p = 0.2048, Mean = 0.2048, Variance = 0.1628

### Binomial (Smokers in 10 customers)
- X ~ Binomial(n=10, p=0.2048)
- E(X) = 2.0478, Var = 1.6285, SD = 1.2761
- P(X=0) = 0.1011, P(X=1) = 0.2604, P(X=2) = 0.3018, P(X>=3) = 0.3367

![Binomial PMF](phase3_binomial_pmf.png)

### Geometric (Trials until first smoker)
- Mean = 4.8832, Variance = 18.9625, P(T=3) = 0.1295

### Exponential (Charges model)
- Mean = 13270.42, lambda = 0.00007536, Variance = 176104107.10
- P(Y <= 10000) ≈ 0.5293, P(Y > 20000) ≈ 0.2215

### Normal (BMI model)
- Mean = 30.66, SD = 6.10, Variance = 37.19
- For BMI = 35: z = 0.7111
- P(BMI > 35) Normal approx = 0.2385 vs Empirical = 0.2362
- P(-1.96 < Z < 1.96) = 0.9500

### Central Limit Theorem Demonstration (n=30, 1000 samples)
- Population mean = 13270.42, Population SD = 12110.01
- Mean of sample means = 13316.16
- Observed SD of sample means = 2249.24
- Theoretical SE = sigma/sqrt(n) = 2210.98

Even though raw charges are skewed, sample means form an approximately normal shape centered near the population mean. This demonstrates the Central Limit Theorem.

![CLT Demonstration](phase3_clt_demonstration.png)

---

## 6. Phase 4 — Estimation, Confidence Intervals, and Hypothesis Testing

### Point Estimates and 95% Confidence Intervals
- Mean charges: 13270.42, SE = 331.07, 95% CI = **(12620.95, 13919.89)**
- Mean BMI: 30.66, SE = 0.1667, 95% CI = **(30.34, 30.99)**
- Smoker proportion: 0.2048, SE = 0.0110, 95% CI = **(0.1832, 0.2264)**

![Confidence Intervals](phase4_confidence_intervals.png)

### Hypothesis Tests (alpha = 0.05)

1. **One-sample t-test (Mean charges vs 12000)**
   - H0: mu = 12000, H1: mu != 12000
   - t = 3.8374, p-value = 0.0001
   - Decision: **Reject H0** (average charges differ from 12,000)

2. **One-sample proportion test (Smoker vs 0.20)**
   - H0: p = 0.20, H1: p != 0.20
   - z = 0.4374, p-value = 0.6618
   - Decision: **Fail to reject H0** (smoker proportion is consistent with 20%)

3. **Two-sample Welch t-test (Charges: Smoker vs Non-smoker)**
   - H0: mu_smoker = mu_nonsmoker
   - Mean smoker = 32050.23, Mean non-smoker = 8434.27
   - t = 32.7519, p-value ≈ 0.00000000
   - Decision: **Reject H0** (strong evidence smokers have higher charges)

4. **Two-sample Welch t-test (BMI: Male vs Female)**
   - H0: mu_male = mu_female
   - Mean male = 30.94, Mean female = 30.38
   - t = 1.6970, p-value = 0.0899
   - Decision: **Fail to reject H0** (no significant BMI difference by sex at 5% level)

![Two Sample Boxplot](phase4_two_sample_boxplot.png)

---

## 7. Integrated Interpretation, Limitations, and Practical Implications

### Integrated Interpretation
- Phase 1 showed charges are right-skewed with high spread.
- Phase 2 showed age has a weak positive correlation (r = 0.299) and explains only 8.94% of charges; Bayes' theorem showed 65% of high-charge customers are smokers.
- Phase 3 confirmed distribution modeling and CLT behavior for sample means.
- Phase 4 confirmed statistically that smokers pay far more on average (32,050.23 vs 8,434.27, p < 0.05), while smoker proportion itself matches 20%.

### Limitations
- Dataset is observational, so causation cannot be claimed.
- Normal-based intervals for skewed charges are approximate.
- Sample may not represent every country or insurance system.
- Regression used only one predictor (age); multiple regression would improve prediction.

### Practical Implications
- Smoking status is a major factor in insurance cost.
- Age alone is not enough to predict charges.
- Decision-makers should use multiple variables (smoking, BMI, age, region) for fair pricing and health planning.

### Conclusion
The statistical investigation supports the claim that smokers have significantly higher average medical insurance charges. Probability, distributions, estimation, and hypothesis testing all point to the same practical conclusion.

---

## 8. Presentation Outline (10–12 Slides)

1. Title and group members
2. Research question and claim
3. Dataset description and variable types
4. Phase 1: Frequency tables and bar/pie charts
5. Phase 1: Histogram, box plot, and charges summary
6. Phase 2: Correlation and regression (age vs charges)
7. Phase 2: Conditional probability and Bayes' theorem result (65% smokers among high charges)
8. Phase 3: Binomial and Normal distribution examples
9. Phase 3: CLT demonstration chart (n=30, 1000 samples)
10. Phase 4: Confidence intervals
11. Phase 4: Hypothesis tests (smoker vs non-smoker charges, p < 0.05)
12. Limitations, practical implications, and conclusion

---

## 9. Group Contribution Statement

- Sadia Shikder Tonni: Dataset selection, Phase 1 descriptive analysis, report formatting
- MeMonira: Phase 2 correlation, regression, probability calculations
- Member 3: Phase 3 distributions and CLT demonstration
- Member 4: Phase 4 confidence intervals, hypothesis tests, slides preparation

*(Replace names with actual group member names before submission.)*

---

## 10. Computational Files

- `phase1.py`, `phase2.py`, `phase3.py`, `phase4.py`
- `insurance.csv`
- `Phase1_Report.md`, `Phase2_Report.md`, `Phase3_Report.md`, `Phase4_Report.md`
- CSV outputs and PNG charts in the same project folder
"""

out = BASE_DIR / "STA281_Actual_Project_Technical_Report.md"
out.write_text(report, encoding="utf-8")

print("SUCCESS! Actual final technical report created:")
print(out)