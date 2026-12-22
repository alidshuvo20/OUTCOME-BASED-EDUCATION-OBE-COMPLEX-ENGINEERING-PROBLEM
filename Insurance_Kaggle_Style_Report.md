# Kaggle-Style EDA Report — Insurance Dataset

## 1. Dataset Overview
- Rows: 1338, Columns: 7
- Missing values: 0
- Numeric columns: ['age', 'bmi', 'children', 'charges']
- Categorical columns: ["sex", "smoker", "region"]

## 2. Summary Statistics (Numeric)
| index | age | bmi | children | charges |
|---|---|---|---|---|
| count | 1338.0 | 1338.0 | 1338.0 | 1338.0 |
| mean | 39.21 | 30.66 | 1.09 | 13270.42 |
| std | 14.05 | 6.1 | 1.21 | 12110.01 |
| min | 18.0 | 15.96 | 0.0 | 1121.87 |
| 25% | 27.0 | 26.3 | 0.0 | 4740.29 |
| 50% | 39.0 | 30.4 | 1.0 | 9382.03 |
| 75% | 51.0 | 34.69 | 2.0 | 16639.91 |
| max | 64.0 | 53.13 | 5.0 | 63770.43 |

## 3. Skewness
- age: 0.056
- bmi: 0.284
- children: 0.938
- charges: 1.516 (right-skewed)

## 4. Correlation Matrix
| index | age | bmi | children | charges |
|---|---|---|---|---|
| age | 1.0 | 0.109 | 0.042 | 0.299 |
| bmi | 0.109 | 1.0 | 0.013 | 0.198 |
| children | 0.042 | 0.013 | 1.0 | 0.068 |
| charges | 0.299 | 0.198 | 0.068 | 1.0 |

Chart saved: `kaggle_style_correlation_heatmap.png`

## 5. Group Comparison (Categorical vs Charges)

### By Smoker
| smoker | count | mean | median | std |
|---|---|---|---|---|
| no | 1064 | 8434.27 | 7345.41 | 5993.78 |
| yes | 274 | 32050.23 | 34456.35 | 11541.55 |

### By Sex
| sex | count | mean | median | std |
|---|---|---|---|---|
| female | 662 | 12569.58 | 9412.96 | 11128.7 |
| male | 676 | 13956.75 | 9369.62 | 12971.03 |

### By Region
| region | count | mean | median | std |
|---|---|---|---|---|
| northeast | 324 | 13406.38 | 10057.65 | 11255.8 |
| northwest | 325 | 12417.58 | 8965.8 | 11072.28 |
| southeast | 364 | 14735.41 | 9294.13 | 13971.1 |
| southwest | 325 | 12346.94 | 8798.59 | 11557.18 |

Chart saved: `kaggle_style_group_comparison.png`

## 6. Key Insights (Kaggle-Style Conclusion)
1. Smokers have much higher average charges (32050.23) than non-smokers (8434.27).
2. Charges are right-skewed (skewness = 1.52) with many high-cost outliers.
3. Age has weak positive correlation with charges (0.30); BMI has very weak correlation (0.20).
4. Region means are relatively close (12,346.94 to 14,735.41), so region is less influential than smoking status.
