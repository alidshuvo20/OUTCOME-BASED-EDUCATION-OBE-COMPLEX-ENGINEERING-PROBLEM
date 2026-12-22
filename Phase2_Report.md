# Phase 2 Report — Correlation, Regression, and Probability Foundations

## 1. Covariance and Correlation
- Pair 1: `age` and `charges`
  - Sample covariance = 50874.8023
  - Pearson correlation r = 0.2990
- Pair 2: `bmi` and `charges`
  - Sample covariance = 14647.3044
  - Pearson correlation r = 0.1983

**Interpretation:** Positive covariance and positive correlation indicate that as age (or BMI) increases, insurance charges tend to increase. The relationship is weak-to-moderate for BMI and moderate for age.

## 2. Simple Least-Squares Linear Regression
Model: **charges = 3165.89 + 257.7226 × age**

| Quantity | Value |
|---|---|
| Intercept (b0) | 3165.885 |
| Slope (b1) | 257.7226 |
| R-squared | 0.0894 |
| Correlation (r) | 0.299 |

**Interpretation:** For each additional year of age, predicted charges increase by about 257.72 units, on average. The intercept 3165.89 is the predicted charge when age = 0 (mathematical baseline, not practically meaningful). R-squared = 0.0894, meaning about 8.94% of variation in charges is explained by age alone.

Scatter plots saved:
- `phase2_scatter_regression_age_charges.png`
- `phase2_scatter_regression_bmi_charges.png`

## 3. Sample Space and Events
The sample space S consists of all 1338 customer records in the dataset.
Relevant events:
- A = customer is a smoker
- B = customer has BMI >= 30 (obese)
- C = customer is from southeast region
- D = customer has charges above the mean

## 4. Probability Rules
- P(Smoker) = 0.2048
- P(Obese) = 0.5284
- P(Southeast) = 0.2720
- P(High charges) = 0.3139
- P(Smoker AND Obese) = 0.1084
- P(Smoker OR Obese) = 0.6248
- Complement rule: P(Not Smoker) = 1 - P(Smoker) = 0.7952
- Addition rule check: P(A U B) = P(A)+P(B)-P(A∩B) = 0.6248

## 5. Counting Principles
- Possible profiles by sex (2) × smoker (2) × region (4) = 16
- Number of ways to choose 2 customers from 1338: C(1338,2) = 894453
- Number of smoker/non-smoker pairs = 274 × 1064 = 291536

## 6. Conditional Probability and Independence
- P(Obese | Smoker) = 0.5292
- P(Smoker | Obese) = 0.2051
- P(Smoker) × P(Obese) = 0.1082
- P(Smoker AND Obese) = 0.1084

**Independence check:** P(A∩B) is close to P(A)P(B) if the difference is small. Here the two events are approximately independent.

## 7. Bayes' Theorem
Events:
- H = customer is a smoker
- E = customer has high charges (> mean)

Given:
- P(Smoker) = 0.2048
- P(High charges | Smoker) = 0.9964
- P(High charges | Not Smoker) = 0.1382

Bayes' result:
- P(Smoker | High charges) = 0.6500

**Interpretation:** Among high-charge customers, about 65.00% are smokers according to Bayes' theorem.

## 8. Conclusion of Phase 2
Age has a positive linear relationship with charges. Probability rules and Bayes' theorem show that smoking is strongly associated with high insurance charges.
