# Phase 4 Report — Estimation, Confidence Intervals, Hypothesis Testing, and Interpretation

## 1. Point Estimates and 95% Confidence Intervals
- **Mean charges:** point estimate = 13270.42, SE = 331.07, 95% CI = (12620.95, 13919.89)
- **Mean BMI:** point estimate = 30.66, SE = 0.1667, 95% CI = (30.34, 30.99)
- **Smoker proportion:** point estimate = 0.2048, SE = 0.0110, 95% CI = (0.1832, 0.2264)

**Interpretation:** We are 95% confident that the true population mean insurance charge lies between 12620.95 and 13919.89. Similarly for BMI and smoker proportion.

## 2. Hypothesis Tests (alpha = 0.05)

### 2.1 One-sample t-test — Mean Charges
- H0: mu_charges = 12000
- H1: mu_charges != 12000
- Test statistic t = 3.8374
- p-value = 0.000130
- Decision: **Reject H0**
- Context: Based on the sample, the average charge differs from 12,000 at the 5% significance level.

### 2.2 One-sample proportion z-test — Smoker Proportion
- H0: p = 0.20
- H1: p != 0.20
- Test statistic z = 0.4374
- p-value = 0.661812
- Decision: **Fail to reject H0**
- Context: The sample smoker proportion (0.2048) is close to 0.20; based on the p-value we make the decision above.

### 2.3 Two-sample Welch t-test — Charges (Smoker vs Non-smoker)
- H0: mu_smoker = mu_nonsmoker
- H1: mu_smoker != mu_nonsmoker
- Mean smoker = 32050.23, Mean non-smoker = 8434.27
- Test statistic t = 32.7519
- p-value = 0.00000000
- Decision: **Reject H0**
- Context: There is very strong statistical evidence that smokers have different average charges from non-smokers.

### 2.4 Two-sample Welch t-test — BMI (Male vs Female)
- H0: mu_male = mu_female
- H1: mu_male != mu_female
- Mean male = 30.94, Mean female = 30.38
- Test statistic t = 1.6970
- p-value = 0.089924
- Decision: **Fail to reject H0**
- Context: No significant difference between male and female average BMI if p-value >= 0.05.

## 3. Integrated Interpretation (Phases 1–4)
- **Phase 1 (Descriptive):** Charges are right-skewed with mean 13270.42, median 9382.03, and high variability. Smokers are ~20.5% of the sample. Z-score analysis found 107 high-charge outliers.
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
| Test | Null Hypothesis | Test Statistic | p-value | Decision (alpha=0.05) |
|---|---|---|---|---|
| One-sample t-test (Charges vs 12000) | mu = 12000 | 3.8374 | 0.00013 | Reject H0 |
| One-sample proportion z-test (Smoker vs 0.20) | p = 0.20 | 0.4374 | 0.661812 | Fail to reject H0 |
| Two-sample Welch t-test (Charges Smoker vs Non-smoker) | mu_smoker = mu_nonsmoker | 32.7519 | 0.0 | Reject H0 |
| Two-sample Welch t-test (BMI Male vs Female) | mu_male = mu_female | 1.697 | 0.089924 | Fail to reject H0 |

Charts saved:
- `phase4_confidence_intervals.png`
- `phase4_two_sample_boxplot.png`
