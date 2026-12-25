# Week 4 — HR Metrics & Predictive Analytics

## Employee Inactive-Status Prediction (Attrition Proxy)

This project extends Weeks 1–3 using the same Cleaned_Employee_Dataset.csv. No new dataset is introduced and the source CSV is not modified.

**Target caution:** The source contains Active, Inactive and Pending, but no verified attrition event or exit date. Inactive is used only as a proxy label; Active is the comparison class; Pending is excluded. Do not describe this as a verified resignation predictor.

## Main finding
The tuned Logistic Regression achieved test ROC-AUC 0.497. The Decision Tree was selected by training cross-validation (CV ROC-AUC 0.541), but its held-out test ROC-AUC was 0.440. Performance is weak; the model must not be used for real employee-level decisions.

## Deliverables
- HR_Week4_Predictive_Analytics.ipynb — explained, executable notebook.
- HR_Week4_Predictive_Analytics.py — standalone modeling script.
- HR_Week4_Predictive_Analytics_Report.md — full report and HR interpretation.
- HR_Attrition_Proxy_Model.joblib — fitted pipeline for learning/reproducibility only.
- model_evaluation_metrics.csv and model_metadata.json.
- charts/ — status distribution, ROC curve, confusion matrix and metric comparison.

## Reproduce
Open the notebook in Colab/Jupyter. Keep the existing CSV in ../data-cleaning/ relative to this folder, or upload that same CSV beside the notebook. Install packages from requirements.txt and run all cells.

## Limitations
Age is missing for 20.7% of the source and has only four observed values. Pending records are excluded. There is no exit date or observation date. Dataset provenance and representativeness are not established. The model is not approved for operational HR use.
