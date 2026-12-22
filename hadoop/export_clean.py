import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv(r"C:\Users\Sucharitha N\Downloads\News_Media_Fraud_Detection_Project\.env")

conn = mysql.connector.connect(
    host=os.getenv("MYSQL_HOST"),
    port=int(os.getenv("MYSQL_PORT", "3306")),
    user=os.getenv("MYSQL_USER"),
    password=os.getenv("MYSQL_PASSWORD"),
    database=os.getenv("MYSQL_DATABASE")
)

cursor = conn.cursor()

output_file = r"C:\Users\Sucharitha N\Downloads\News_Media_Fraud_Detection_Project\data\processed\news_clean.tsv"

os.makedirs(os.path.dirname(output_file), exist_ok=True)

cursor.execute("SELECT label, title, text FROM news_articles ORDER BY id")

count = 0

with open(output_file, "w", encoding="utf-8", newline="") as file:
    for label, title, text in cursor:
        title = str(title or "").replace("\t", " ").replace("\n", " ").replace("\r", " ")
        text = str(text or "").replace("\t", " ").replace("\n", " ").replace("\r", " ")
        file.write(f"{label}\t{title} {text}\n")
        count += 1

cursor.close()
conn.close()

print(f"Exported rows: {count}")
print(f"Output file: {output_file}")
