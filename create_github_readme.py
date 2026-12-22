from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

readme = """# STA281 — Statistical Analysis and Probabilistic Modeling of a Real-World Dataset

**Course:** STA281 — Statistical Methods & Probability  
**Program:** B.Sc. in Computer Science and Engineering (CSE)  
**Semester:** Fall 2026  
**Course Teacher:** Shifat Ahmed  

## Project Overview
This project analyzes the **Medical Cost Personal Dataset (Insurance)** using Python. It covers all four OBE project phases:
- **Phase 1:** Dataset selection, variable classification, frequency tables, charts, descriptive statistics, z-scores, and box plots.
- **Phase 2:** Covariance, correlation, simple linear regression, probability rules, counting principles, conditional probability, and Bayes' theorem.
- **Phase 3:** Random variables, Bernoulli/Binomial/Geometric/Exponential/Normal distributions, and Central Limit Theorem demonstration.
- **Phase 4:** Point estimates, 95% confidence intervals, one-sample and two-sample hypothesis tests, interpretation, limitations, and conclusion.

## Dataset
- **Name:** Medical Cost Personal Dataset (`insurance.csv`)
- **Source:** Kaggle / GitHub (`stedy/Machine-Learning-with-R-datasets`)
- **Size:** 1338 rows × 7 columns
- **Missing values:** 0
- **Anonymization:** No personally identifiable information (PII) present.

### Variable Classification
- **Categorical:** `sex`, `smoker`, `region`
- **Quantitative:** `age`, `bmi`, `children`, `charges`

## Key Results
- Sample size: **1338 customers**
- Smokers: **20.48%** (274), Non-smokers: **79.52%** (1064)
- Mean charges: **13,270.42**, Median: **9,382.03**, SD: **12,110.01**
- Skewness of charges: **1.516** (right-skewed), outliers with |z| > 2: **107**
- Age vs charges correlation: **r = 0.2990**
- Regression: `charges = 3165.89 + 257.7226 × age` (R² = **0.0894**)
- Bayes' theorem: `P(Smoker | High charges) = 0.6500` (65%)
- 95% CI mean charges: **(12620.95, 13919.89)**
- Two-sample Welch t-test (Charges Smoker vs Non-smoker):  
  - Mean smoker = **32,050.23**, Mean non-smoker = **8,434.27**  
  - t = **32.7519**, p < **0.0001** → reject H0

## Repository Files
- `insurance.csv` — raw dataset
- `phase1.py`, `phase2.py`, `phase3.py`, `phase4.py` — phase analysis scripts
- `kaggle_style_insurance.py` — Kaggle-style EDA script
- `executive_style_insurance.py` — non-technical executive summary script
- `finalize_all_corrected.py` — builds corrected final report and 12-slide presentation
- `final_pdf_builder.py` — builds final HTML report with embedded charts
- `Phase1_Report.md` to `Phase4_Report.md` — phase reports
- `STA281_Actual_Project_Technical_Report.md` — final technical report source
- `STA281_Final_Report_With_Charts.html` — report with embedded charts
- `STA281_Presentation_12_Slides.html` — 12-slide presentation
- Output CSVs and PNG charts

## How to Run
1. Install Python packages:
```bash
pip install pandas numpy matplotlib scipy