import os,pandas as pd
from sklearn.utils import shuffle
os.makedirs('data/processed',exist_ok=True)
a='data/raw/Fake.csv'; b='data/raw/True.csv'
if not (os.path.exists(a) and os.path.exists(b)): raise SystemExit('Place ISOT Fake.csv and True.csv in data/raw/')
fake=pd.read_csv(a); real=pd.read_csv(b); fake['label']=0; real['label']=1
for d in (fake,real):
    if 'text' not in d: raise SystemExit('CSV needs text column.')
    d['text']=d['text'].fillna('').astype(str)
    for col in ['title','subject','date']:
        if col not in d: d[col]=''
df=shuffle(pd.concat([fake,real],ignore_index=True),random_state=42)
df=df[['title','text','subject','date','label']]; df.to_csv('data/processed/news.csv',index=False)
print('Prepared rows:',len(df))
