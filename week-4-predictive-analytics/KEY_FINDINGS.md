# Key Findings — Week 4

- Source records: 1,020; Active 352; Inactive 312; Pending 356.
- Modeling rows: 664; Inactive proxy rate: 47.0%.
- Age missing: 211 records (20.7%); duplicate rows and IDs: 0.
- Logistic Regression test ROC-AUC: 0.497.
- Decision Tree CV ROC-AUC: 0.541; test ROC-AUC: 0.440.
- Decision Tree test metrics: accuracy 44.4%, precision 43.5%, recall 64.5%, F1 0.519.
- Confusion matrix: TN 19, FP 52, FN 22, TP 40.

**Interpretation:** model ranking performance is weak. A majority-class baseline reached 53.4% accuracy but zero Inactive recall. Accuracy alone is misleading. Inactive is only a proxy label, not a verified resignation. Do not use the model for employee decisions.
