# Week 3 — Data Visualization & Reporting

This folder completes the Week 3 HR analytics task by turning the Week 1 cleaned employee dataset and Week 2 statistical findings into an HR dashboard, supporting charts and a written report.

## Files
- `HR_Week3_Dashboard.ipynb` — commented, end-to-end Python workflow.
- `HR_Week3_Report.md` — report explaining the visuals, findings, recommendations and limitations.
- `HR_Dashboard.svg` — static dashboard preview for quick viewing on GitHub.
- Running the notebook creates `HR_Dashboard.png` and individual chart images in a `charts/` folder.

## Workflow
1. Load the Week 1 cleaned CSV.
2. Check dataset size, missing values and duplicate records.
3. Calculate headline HR indicators and grouped summaries.
4. Create labelled charts for status, performance, department, work arrangement, hiring trend and salary comparisons.
5. Assemble and export a one-page dashboard.
6. Interpret the patterns and explain limitations and practical HR recommendations.

## Run the notebook
Open the notebook in Jupyter or Google Colab and run all cells from top to bottom. Keep `Cleaned_Employee_Dataset.csv` beside the notebook, or retain the repository's `data-cleaning` folder beside this folder. Install dependencies if needed:

```bash
pip install -r requirements.txt
```

## Important interpretation notes
- Age is missing for 211 records (20.7%) and has only four distinct observed values.
- Pending status should be defined by HR before it is treated as active or inactive.
- Statistical non-significance does not prove that no relationship exists.
- Salary values use source dataset units; the source does not specify a currency.
- This exploratory dashboard should not be used alone for individual employment decisions.
