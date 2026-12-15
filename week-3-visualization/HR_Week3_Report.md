# HR Data Visualization & Reporting — Week 3
**Yuvaintern | HR Data Analytics**

## 1. Introduction
This report presents the employee data findings in a visual format that can be understood by HR professionals and non-technical readers. It builds on the cleaned dataset prepared in Week 1 and the statistical analysis completed in Week 2. The aim is to make workforce patterns easier to review while being clear about what the data cannot establish.

## 2. Dataset and scope
The analysis uses 1,020 employee records and 12 original columns. Names, email addresses, phone numbers and employee IDs are not used as analytical measures. The dataset has 211 missing age values (20.7%), and only four distinct observed ages (25, 30, 35 and 40). Age is therefore treated as a data-quality limitation rather than a central visualization. The Week 2 checks found no duplicate rows or duplicate employee IDs.

## 3. Dashboard design
The dashboard uses a restrained purple, teal and neutral palette. Summary indicators appear first, followed by charts for employee status, performance ratings, department distribution and joining-year trend. Category comparisons use bar charts; the hiring pattern uses a line chart. Titles and axis labels are included to make the visuals understandable without technical explanation. Salary values are described in the dataset's units because the source does not specify a currency.

## 4. Main findings
### Employee status
There are 352 Active employees, 312 Inactive employees and 356 Pending employees. The groups are close in size. HR should confirm what Pending means operationally before treating it as an employment outcome.

### Performance ratings
Good is the largest rating group with 270 employees. Average and Excellent each include 267 employees, while Poor includes 216. The dataset does not provide rating criteria or performance history, so this chart should be used for monitoring rather than judging performance quality.

### Department distribution
Department totals combine the department-region labels. DevOps and Sales have the largest headcounts in this dataset, while Cloud Tech has the smallest. Headcount alone does not show workload, productivity or whether a team is understaffed.

### Work arrangement
There are 513 remote employees and 507 on-site employees, a nearly even split. Week 2 did not find statistically significant evidence of an association between work arrangement and performance rating (chi-square = 1.857, df = 3, p = 0.603). This does not prove that work arrangement has no effect.

### Joining-year trend
Joining counts were 203 in 2020, 189 in 2021, 183 in 2022, 228 in 2023 and 217 in 2024. The pattern shows a decline through 2022 followed by an increase. It does not explain why hiring changed.

### Salary comparisons
Average salary was 85,164.30 in the dataset's units. The Week 2 Kruskal–Wallis test did not find statistically significant evidence of salary distribution differences across performance groups (H = 1.434, p = 0.698). This is not proof of pay fairness. Job role, level, location-specific pay bands and experience are not available for a full pay-equity assessment.

## 5. Statistical findings carried forward
- Age and salary had a weak positive Spearman association (rho = 0.090, p = 0.011). The association is small, and age is substantially incomplete and coarse.
- Performance rating was not significantly associated with salary (rho = 0.011, p = 0.719), tenure (rho = 0.052, p = 0.095) or age (rho = -0.016, p = 0.643) in the Week 2 tests.
- The IQR screening did not flag age or salary observations outside the calculated fences. This does not rule out every possible data-quality issue.

## 6. Recommendations for HR
1. Confirm the operational meaning of Pending and report it separately until clarified.
2. Review department headcount alongside workload, vacancies and business priorities.
3. Monitor performance ratings over multiple review cycles and apply consistent rating criteria.
4. Compare remote and on-site outcomes using role type, attendance, output quality and employee feedback. Avoid causal claims from this dataset.
5. Investigate the hiring pattern using recruitment pipeline and workforce planning records.
6. Improve age-data completeness at collection and document why the field is required. Do not fill missing ages with invented values.
7. Add job role, job level, location and salary-band information before conducting pay-equity analysis.

## 7. Limitations
This is an exploratory analysis, not a causal study. Age is incomplete and has only four observed values. Department-region groups are relatively small. The dataset lacks job role, job level, salary grade, recruitment funnel data, productivity measures and performance history. Statistical non-significance does not prove that a relationship is absent. The dashboard should support questions and monitoring, not be used alone for individual employment decisions.

## 8. Conclusion
The visualizations summarize workforce status, performance ratings, department distribution, work arrangement and hiring patterns. The clearest observations are the near-even remote/on-site split, similar sizes of the status groups and the increase in joining counts after 2022. The analysis also highlights data limitations that HR should address before making staffing, pay or performance decisions.

## Appendix: Reproducing the project
Open `HR_Week3_Dashboard.ipynb` in Jupyter or Google Colab. Keep `Cleaned_Employee_Dataset.csv` beside the notebook, or retain the repository's `data-cleaning` folder beside the Week 3 folder. Run all cells from top to bottom. The notebook generates `HR_Dashboard.png` and the individual charts in `charts/`.

**Data source:** Week 1 cleaned employee dataset in this repository.  
**Salary note:** Values are in the source dataset's units. The source does not specify INR, USD or another currency.
