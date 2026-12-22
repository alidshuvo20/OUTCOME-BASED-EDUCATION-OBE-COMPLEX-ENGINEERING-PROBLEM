# Phase 1 Report — Dataset Selection and Descriptive Statistics

## 1. Dataset
- **Dataset name:** Medical Cost Personal Dataset (Insurance)
- **Source:** Kaggle / GitHub (stedy Machine-Learning-with-R-datasets)
- **Total rows (sample size n):** 1338
- **Total columns:** 8
- **Population:** All health insurance customers represented by this dataset.
- **Sample:** The 1338 individual customer records in `insurance.csv`.
- **Experimental unit:** One individual insurance customer.
- **Variables:**
  - Categorical: `sex`, `smoker`, `region`
  - Quantitative: `age`, `bmi`, `children`, `charges`

## 2. Frequency and Relative Frequency
### Smoker
| Category | Frequency | Relative Frequency (%) |
|---|---|---|
| no | 1064 | 79.52 |
| yes | 274 | 20.48 |

### Sex
| Category | Frequency | Relative Frequency (%) |
|---|---|---|
| female | 662 | 49.48 |
| male | 676 | 50.52 |

### Region
| Category | Frequency | Relative Frequency (%) |
|---|---|---|
| northeast | 324 | 24.22 |
| northwest | 325 | 24.29 |
| southeast | 364 | 27.2 |
| southwest | 325 | 24.29 |

## 3. Descriptive Statistics
| Variable | Count | Mean | Median | Mode | Variance | Std Dev | Min | Q1 (25%) | Q2 (50%) | Q3 (75%) | IQR | P10 | P90 | Max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| age | 1338 | 39.21 | 39.0 | 18.0 | 197.4 | 14.05 | 18.0 | 27.0 | 39.0 | 51.0 | 24.0 | 19.0 | 59.0 | 64.0 |
| bmi | 1338 | 30.66 | 30.4 | 32.3 | 37.19 | 6.1 | 15.96 | 26.3 | 30.4 | 34.69 | 8.4 | 22.99 | 38.62 | 53.13 |
| charges | 1338 | 13270.42 | 9382.03 | 1639.56 | 146652372.15 | 12110.01 | 1121.87 | 4740.29 | 9382.03 | 16639.91 | 11899.63 | 2346.53 | 34831.72 | 63770.43 |

## 4. Five-Number Summary for Charges
- Min = 1121.87
- Q1 = 4740.29
- Median = 9382.03
- Q3 = 16639.91
- Max = 63770.43

## 5. Z-scores
- Mean charges = 13270.42
- Std dev charges = 12110.01
- Number of values with |z| > 2: 107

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
