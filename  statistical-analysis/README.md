# HR Data: Statistical Analysis & Trend Identification (Week 2)

Statistical analysis of the cleaned employee dataset from Week 1 (1,020 employees, joined 2020-2024).

## Files
| File | Description |
|---|---|
| `HR_Week2_Statistical_Analysis_Improved.ipynb` | Main report: code, charts, tables and written interpretations |
| `HR_Analysis_Output.xlsx` | Exported analysis file: descriptive stats, group summaries, hiring trend, test results, analyzed data |
| `Cleaned_Employee_Dataset.csv` | Input dataset (Week 1 output) |
| `requirements.txt` | Python libraries needed to rerun the notebook |

## How to reproduce
1. Put `Cleaned_Employee_Dataset.csv` in the same folder as the notebook (in Google Colab, upload it with the folder icon).
2. Install the libraries: `pip install -r requirements.txt` (Colab already has them).
3. Open the notebook and run all cells. The last cell creates `HR_Analysis_Output.xlsx`.

## What the analysis covers
- **Data quality:** missing values, duplicates, data types
- **Descriptive statistics:** mean, median, mode, variance, skewness, kurtosis, range, outlier screening (IQR rule)
- **Visualizations:** histograms, box plots, scatter plot, stacked bar chart, hiring trend
- **Trend analysis:** hires and mean salary by join year
- **Inferential statistics:** Spearman correlation (age vs salary; performance vs salary, tenure, age), Kruskal-Wallis (salary by performance rating), chi-square (remote work vs performance, missing age vs department-region)

## Key findings
- Salary is evenly spread (about $50k to $120k, mean about $85k) with no outliers.
- Performance is not related to salary, tenure or age, and salary does not differ by performance rating (Kruskal-Wallis p = 0.70).
- Remote-work status and performance rating are independent (chi-square p = 0.60).
- Age has a weak positive relationship with salary (rho = 0.09, p = 0.011), explaining under 1% of the variation.
- Hiring dipped in 2022 (183) and recovered in 2023-2024 (228 and 217).
- 20.7% of ages are missing, with no evidence that they are concentrated in one department-region.

## Limitations
Results are exploratory. Age has only four observed values and 21% are missing, department-region groups are small, and the data show very few relationships overall and may be simulated. The dataset has no job role, job level or performance history, so associations should not be interpreted causally.
