import os,json,pandas as pd,joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score,roc_auc_score,confusion_matrix
os.makedirs('models',exist_ok=True); os.makedirs('reports',exist_ok=True)
if not os.path.exists('data/processed/news.csv'): raise SystemExit('Run prepare_dataset.py first')
df=pd.read_csv('data/processed/news.csv').fillna('')
texts=(df.title.astype(str)+' '+df.text.astype(str)).str.strip(); y=df.label.astype(int)
tr,te,yt,yv=train_test_split(texts,y,test_size=.2,random_state=42,stratify=y)
vec=TfidfVectorizer(stop_words='english',max_features=50000,ngram_range=(1,2),min_df=2,sublinear_tf=True)
X=vec.fit_transform(tr); V=vec.transform(te)
models={'Logistic Regression':LogisticRegression(max_iter=1000,class_weight='balanced'),'Random Forest':RandomForestClassifier(n_estimators=120,n_jobs=-1,class_weight='balanced_subsample',random_state=42)}
result={}; best=None; bestf=-1; bestname=''
for name,m in models.items():
 m.fit(X,yt); p=m.predict(V); prob=m.predict_proba(V)[:,1]
 met={'accuracy':float(accuracy_score(yv,p)),'precision':float(precision_score(yv,p,zero_division=0)),'recall':float(recall_score(yv,p,zero_division=0)),'f1':float(f1_score(yv,p,zero_division=0)),'roc_auc':float(roc_auc_score(yv,prob)),'confusion_matrix':confusion_matrix(yv,p).tolist()}
 result[name]=met; print(name,{k:round(met[k],4) for k in ['accuracy','precision','recall','f1','roc_auc']})
 if met['f1']>bestf: bestf=met['f1']; best=m; bestname=name
joblib.dump({'model':best,'vectorizer':vec,'model_name':bestname},'models/model_bundle.joblib')
json.dump({'models':result,'selected_model':bestname},open('reports/metrics.json','w',encoding='utf-8'),indent=2)
print('Saved model:',bestname)
