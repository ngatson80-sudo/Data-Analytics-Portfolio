# Telco Customer Churn Prediction

## Project overview
An academic machine-learning project to analyze customer churn in a telecommunications dataset and identify customers who may be at risk of leaving.

## Dataset
- Telco Customer Churn dataset: 7,043 records and 21 original columns.
- Preprocessing includes handling blank values in `TotalCharges`, removing the customer identifier, encoding categorical variables, scaling features, and addressing class imbalance.
- The dataset is not included in this repository. Download the public Telco Customer Churn CSV and place it beside the script before running.

## Workflow
1. Data cleaning and exploratory data analysis (EDA).
2. Feature encoding and train/test split.
3. Compare classification approaches, including Logistic Regression, AdaBoost, and XGBoost; the wider coursework also explores KNN, SVM, Naive Bayes, Decision Tree, Random Forest, LightGBM, Gradient Boosting, and MLP.
4. Handle class imbalance with oversampling approaches, including RandomOverSampler / SMOTE in the coursework.
5. Evaluate using Accuracy, Precision, Recall, F1-score, ROC-AUC, and confusion matrix.
6. Use the selected XGBoost model to estimate churn probability and assign a risk level.

## Selected model results
The final comparison recorded in the coursework reports the following XGBoost test-set results:

| Metric | Result |
|---|---:|
| Accuracy | 76.53% |
| F1-score | 63.89% |
| ROC-AUC | 84.64% |
| Recall | 78.44% |
| Precision | 53.89% |

These are results reported by the submitted coursework notebook, not independently reproduced benchmarks. Model selection should consider recall and precision together because false negatives and false positives have different business costs.

## Key business observations
The project discusses contract type, tenure, and availability of Online Security / Tech Support among factors associated with churn. These are analytical observations from the project, not causal conclusions.

## Files
- `predict_churn_xgboost.py` — standalone training, evaluation, and batch prediction script.
- `requirements.txt` — Python dependencies.

## Run
```bash
pip install -r requirements.txt
python predict_churn_xgboost.py --data WA_Fn-UseC_-Telco-Customer-Churn.csv
```

The script saves the trained model bundle and evaluation outputs locally. Do not load pickle files from untrusted sources.

## Tools
Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, XGBoost, imbalanced-learn.

## Notes
- This is an academic portfolio project, not a production churn system.
- The metrics above are copied from the project notebook; they have not been independently rerun in this repository.
- No claim is made that the model has been deployed in a live business environment.
