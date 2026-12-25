# Week 4 — HR Metrics & Predictive Analytics

## Employee Inactive-Status Prediction (Attrition Proxy)

This project extends Weeks 1–3 using the same `Cleaned_Employee_Dataset.csv`. No new dataset is introduced and the source CSV is not modified.

**Target caution:** The source contains Active, Inactive and Pending, but no verified attrition event or exit date. Inactive is used only as a proxy label; Active is the comparison class; Pending is excluded. This is not a verified resignation predictor.

## Main finding

Logistic Regression achieved held-out test ROC-AUC 0.497. The Decision Tree was selected using training cross-validation (CV ROC-AUC 0.541), but its held-out test ROC-AUC was 0.440. Its test accuracy was 44.4%, precision 43.5%, recall 64.5% and F1-score 0.519. The model performed weakly and should not be used for employee-level decisions.

## Deliverables in this GitHub folder

- `HR_Week4_Predictive_Analytics.ipynb` — explained notebook with code; run all cells from top to bottom to reproduce the outputs.
- `HR_Week4_Predictive_Analytics.py` — standalone modeling script.
- `HR_Week4_Predictive_Analytics_Report.md` — report and HR interpretation.
- `KEY_FINDINGS.md` — concise findings.
- `model_evaluation_metrics.csv` and `model_metadata.json`.
- `charts/02_roc_curve.svg` and `charts/03_confusion_matrix.svg` — evaluation visualizations.

The downloadable submission ZIP also contains the Word and PDF reports, the fitted `joblib` pipeline, and PNG versions of all four charts.

## Reproduce

Open the notebook in Google Colab/Jupyter. Keep the existing CSV in `../data-cleaning/Cleaned_Employee_Dataset.csv` relative to this notebook, or upload that same CSV beside the notebook and adjust `DATA_PATH`. Install packages from `requirements.txt` and run all cells.

## Methods

The modeling sample contains 664 Active/Inactive rows; 356 Pending records are excluded. The workflow uses an 80/20 stratified train/test split (random state 42), five-fold stratified cross-validation on training data, and GridSearchCV. Logistic Regression and Decision Tree are compared. Numeric imputation/scaling and categorical imputation/one-hot encoding are inside a pipeline to reduce leakage risk.

## Limitations and responsible use

Age is missing in 211 of 1,020 source records (20.7%) and has only four observed values. Pending records are excluded, which may introduce selection bias. There is no verified exit date or observation date, so this is not a time-to-event forecast. Dataset provenance and representativeness are not established. Inactive is a proxy label, not confirmed voluntary attrition. The model is a learning demonstration only and must not be used to rank, target or make decisions about employees.
