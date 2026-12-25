# Week 4 — HR Metrics & Predictive Analytics
## Employee inactive-status prediction (attrition proxy)

### Executive summary
This project reuses the existing cleaned HR dataset from Weeks 1–3. It contains 1,020 records: 352 Active, 312 Inactive and 356 Pending. The source has no separate verified resignation event or exit date. Inactive is therefore used only as an attrition proxy (target 1), Active is the comparison class (target 0), and Pending is excluded because its outcome is unclear.

Two classifiers were compared using an 80/20 stratified split and five-fold cross-validation on training data. Logistic Regression achieved held-out test ROC-AUC 0.497. Decision Tree achieved cross-validation ROC-AUC 0.541 but test ROC-AUC 0.440. The Decision Tree was selected by training CV, but its test performance was weak and did not generalize.

### Data preparation
- Modeling sample: 664 Active/Inactive rows; 356 Pending rows excluded.
- Age is missing in 211 of 1,020 source records (20.7%).
- Duplicate rows: 0; duplicate employee IDs: 0.
- Employee IDs, names, email, phone and Status were excluded from predictors. Status defines the target; including it would cause target leakage.
- Department_Region was split into Department and Region; Join_Date was represented by joining year and month.
- Numeric fields were median-imputed and standardized. Categorical fields were most-frequent imputed and one-hot encoded inside the model pipeline.

### Modeling and validation
Logistic Regression was used as a simple binary-classification baseline. Decision Tree was added to test non-linear splits. Hyperparameters were tuned with GridSearchCV and five-fold StratifiedKFold, using ROC-AUC on training folds. The test set was held out for final evaluation.

| Model | CV ROC-AUC | Accuracy | Precision | Recall | F1 | Test ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 0.502 | 0.481 | 0.443 | 0.435 | 0.439 | 0.497 |
| Decision Tree | 0.541 | 0.444 | 0.435 | 0.645 | 0.519 | 0.440 |

A majority-class baseline achieved 53.4% test accuracy by predicting only Active, but had zero recall for Inactive. This demonstrates why accuracy alone is not enough.

### Main findings and HR interpretation
The selected Decision Tree produced TN=19, FP=52, FN=22 and TP=40. A false positive is an Active record incorrectly flagged Inactive; a false negative is an Inactive record missed by the model. False positives may lead to unnecessary or unfair interventions, while false negatives may cause HR to miss opportunities to understand workforce issues.

The key finding is that the available fields do not provide dependable signal for separating Active and Inactive records. The Decision Tree's test ROC-AUC of 0.440 is below the 0.50 random-ranking reference. The model must not be used to rank, target or make decisions about employees.

### Limitations and recommendations
1. Inactive is a proxy, not a verified voluntary resignation or termination event.
2. Pending records were excluded; this may introduce selection bias.
3. Age is missing in 20.7% of the source and has only four observed values.
4. No exit date or observation/snapshot date exists, so this is not a time-to-event forecast.
5. Dataset provenance and representativeness are not established.
6. A future study should define the exit event, collect reliable exit and observation dates, include relevant approved workforce variables, and undergo privacy and fairness review.

### Conclusion
The project completes the requested predictive analytics workflow: target definition, preprocessing, training/test split, model training, cross-validation, hyperparameter tuning, evaluation metrics, ROC curve, confusion matrix and interpretation. The responsible conclusion is that the old dataset is not sufficient for reliable attrition prediction. The model is a learning demonstration only.
