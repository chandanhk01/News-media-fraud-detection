import os,pandas as pd,mysql.connector
from dotenv import load_dotenv
load_dotenv()
cfg=dict(host=os.getenv('MYSQL_HOST','localhost'),port=int(os.getenv('MYSQL_PORT','3306')),user=os.getenv('MYSQL_USER','root'),password=os.getenv('MYSQL_PASSWORD',''),database=os.getenv('MYSQL_DATABASE','news_fraud'))
df=pd.read_csv('data/processed/news.csv').fillna('')
cn=mysql.connector.connect(**cfg); cur=cn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS news_articles(id BIGINT AUTO_INCREMENT PRIMARY KEY,title TEXT,text LONGTEXT,subject VARCHAR(255),article_date VARCHAR(100),label TINYINT,INDEX(label)) CHARACTER SET utf8mb4")
q='INSERT INTO news_articles(title,text,subject,article_date,label) VALUES(%s,%s,%s,%s,%s)'
batch=[]
for r in df.itertuples(index=False):
 batch.append((str(r.title)[:60000],str(r.text),str(r.subject)[:255],str(r.date)[:100],int(r.label)))
 if len(batch)>=400: cur.executemany(q,batch); cn.commit(); batch=[]
if batch: cur.executemany(q,batch); cn.commit()
cur.close(); cn.close(); print('Loaded data to MySQL.')
