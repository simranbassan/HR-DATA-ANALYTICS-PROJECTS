"""Week 4 HR predictive analytics. Uses the existing cleaned employee CSV only."""
from pathlib import Path
import pandas as pd, json, joblib
from sklearn.model_selection import train_test_split, GridSearchCV, StratifiedKFold
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix
DATA_PATH=Path('../data-cleaning/Cleaned_Employee_Dataset.csv')
if not DATA_PATH.exists(): DATA_PATH=Path('Cleaned_Employee_Dataset.csv')
df=pd.read_csv(DATA_PATH,parse_dates=['Join_Date'])
# Inactive is only a proxy label; Pending is excluded.
work=df[df.Status.isin(['Active','Inactive'])].copy(); y=(work.Status=='Inactive').astype(int)
parts=work.Department_Region.astype(str).str.rsplit('-',n=1,expand=True)
X=pd.DataFrame({'Age':work.Age,'Salary':work.Salary,'Department':parts[0],'Region':parts[1],'Performance_Score':work.Performance_Score,'Remote_Work':work.Remote_Work.astype(str),'Join_Year':work.Join_Date.dt.year,'Join_Month':work.Join_Date.dt.month},index=work.index)
num=['Age','Salary','Join_Year','Join_Month']; cat=['Department','Region','Performance_Score','Remote_Work']
prep=ColumnTransformer([('numeric',Pipeline([('imputer',SimpleImputer(strategy='median')),('scaler',StandardScaler())]),num),('categorical',Pipeline([('imputer',SimpleImputer(strategy='most_frequent')),('onehot',OneHotEncoder(handle_unknown='ignore'))]),cat)])
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=.20,random_state=42,stratify=y)
cv=StratifiedKFold(n_splits=5,shuffle=True,random_state=42)
models={'Logistic Regression':(Pipeline([('prep',prep),('model',LogisticRegression(max_iter=2000,class_weight='balanced',random_state=42))]),{'model__C':[.01,.1,1,10]}),'Decision Tree':(Pipeline([('prep',prep),('model',DecisionTreeClassifier(class_weight='balanced',random_state=42))]),{'model__max_depth':[2,3,4,5,None],'model__min_samples_leaf':[5,10,20]})}
results={}; searches={}
for name,(pipe,grid) in models.items():
    search=GridSearchCV(pipe,grid,cv=cv,scoring='roc_auc',n_jobs=-1).fit(X_train,y_train); searches[name]=search
    pred=search.best_estimator_.predict(X_test); prob=search.best_estimator_.predict_proba(X_test)[:,1]; cm=confusion_matrix(y_test,pred)
    results[name]={'best_params':search.best_params_,'cv_roc_auc':search.best_score_,'accuracy':accuracy_score(y_test,pred),'precision':precision_score(y_test,pred,zero_division=0),'recall':recall_score(y_test,pred,zero_division=0),'f1':f1_score(y_test,pred,zero_division=0),'test_roc_auc':roc_auc_score(y_test,prob),'confusion_matrix':cm.tolist()}
selected=max(searches,key=lambda n:searches[n].best_score_); final_model=searches[selected].best_estimator_
joblib.dump(final_model,'HR_Attrition_Proxy_Model.joblib')
pd.DataFrame(results).T.to_csv('model_evaluation_metrics.csv')
Path('model_metadata.json').write_text(json.dumps({'target':'Inactive=1 proxy; Active=0; Pending excluded','selected_model':selected,'features':list(X.columns),'excluded':['Employee_ID','First_Name','Last_Name','Email','Phone','Status'],'split':'80/20 stratified, random_state=42','validation':'5-fold stratified cross-validation','warning':'Learning exercise only; not a validated HR decision tool.'},indent=2))
print(pd.DataFrame(results).T); print('Selected by training CV:',selected); print('Do not use this model for employee-level decisions.')
