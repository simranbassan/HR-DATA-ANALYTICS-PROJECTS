# HR Data Analysis — Week 2: Statistical Analysis and Trend Identification

## Overview
This project continues the Week 1 HR data-cleaning work. It explores the cleaned employee dataset using descriptive statistics, visualisations, hiring trends, correlation analysis and inferential tests.

**Dataset:** 1,020 employee records and 12 original columns. The input file is the Week 1 output, `Cleaned_Employee_Dataset.csv`.

## Project files
| File | Purpose |
|---|---|
| [HR_Week2_Statistical_Analysis.ipynb](HR_Week2_Statistical_Analysis.ipynb) | Main analysis notebook with Python code, charts, tables and interpretations |
| [HR_Analysis_Output.xlsx](HR_Analysis_Output.xlsx) | Exported statistical summaries, group summaries, test results and analyzed data |
| [Cleaned_Employee_Dataset.csv](Cleaned_Employee_Dataset.csv) | Cleaned input dataset from Week 1 |
| [requirements.txt](requirements.txt) | Python libraries required to run the notebook |

## How to reproduce
1. Download this folder or clone the repository.
2. Keep `Cleaned_Employee_Dataset.csv` in the same working directory as the notebook.
3. Install the dependencies with `pip install -r requirements.txt` (Google Colab usually includes these libraries).
4. Open `HR_Week2_Statistical_Analysis.ipynb` in Jupyter or Google Colab.
5. Run all cells from top to bottom. The final section creates `HR_Analysis_Output.xlsx`.

The notebook calculates employee tenure using a fixed reference date of **1 January 2025**, so the derived tenure values are reproducible.

## Analysis included
- **Data quality:** missing values, data types, unique values and duplicate checks.
- **Descriptive statistics:** mean, median, mode, variance, skewness, kurtosis and range for age and salary.
- **Categorical summaries:** department-region, employment status, performance rating and remote-work status.
- **Visualisations:** histograms, box plot, scatter plot, stacked bar chart and yearly hiring/salary trend charts.
- **Trend analysis:** employee counts and mean salary by joining year.
- **Correlation:** Spearman rank correlations for age and salary, and performance rating against salary, tenure and age.
- **Inferential tests:** Kruskal–Wallis comparison of salary across performance groups; chi-square tests for remote-work status versus performance and missing-age status versus department-region.
- **Outlier screening:** IQR fences for age and salary.

## Findings to explore
- The dataset contains 211 missing age values (20.7%); other columns in the cleaned input are complete.
- Age has only four observed values (25, 30, 35 and 40), which limits the detail and interpretation of age-related analysis.
- The age–salary Spearman association is weak (rho approximately 0.09). Statistical significance should not be confused with a strong or practically important relationship.
- The Kruskal–Wallis test did not find statistically significant evidence of salary distribution differences across performance ratings (p approximately 0.70).
- The chi-square test did not find statistically significant evidence of an association between remote-work status and performance rating (p approximately 0.60).
- Hiring counts declined through 2022 and increased in 2023 and 2024. These are descriptive changes and do not explain why hiring changed.
- The IQR screening did not flag age or salary observations outside its calculated fences; this does not prove that all values are error-free.

## Limitations
This is an exploratory analysis. Age is missing for 20.7% of records and has only four observed values. Department-region groups are relatively small. The dataset does not include job role, job level, salary grade or performance history, so it cannot support conclusions about pay equity or causal relationships. A non-significant statistical test does not prove that no relationship exists. The missing-age chi-square test checks association with department-region only; it cannot establish that age values are missing completely at random, and its expected-frequency assumptions should be checked when interpreting the result.
