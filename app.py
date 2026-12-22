
from flask import Flask, render_template, request
import joblib
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)

MODEL = 'models/model_bundle.joblib'
DB = 'data/predictions.db'


def connect():
    os.makedirs('data', exist_ok=True)

    c = sqlite3.connect(DB)

    c.execute('''
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT,
            label TEXT,
            confidence REAL,
            created_at TEXT
        )
    ''')

    c.commit()
    return c


# ---------------- HOME PAGE ----------------
@app.route('/', methods=['GET', 'POST'])
def home():

    pred = conf = text = err = None

    if request.method == 'POST':

        text = request.form.get('news_text', '').strip()

        if not text:
            err = 'Enter news text.'

        elif not os.path.exists(MODEL):
            err = 'Train model first: python scripts/train_model.py'

        else:
            b = joblib.load(MODEL)

            x = b['vectorizer'].transform([text])

            y = int(b['model'].predict(x)[0])

            pred = 'REAL' if y == 1 else 'FAKE'

            conf = float(max(b['model'].predict_proba(x)[0]))

            # Save prediction to database
            c = connect()

            c.execute(
                '''
                INSERT INTO predictions(text, label, confidence, created_at)
                VALUES (?, ?, ?, ?)
                ''',
                (
                    text,
                    pred,
                    conf,
                    datetime.now().isoformat(timespec='seconds')
                )
            )

            c.commit()
            c.close()

    return render_template(
        'index.html',
        prediction=pred,
        confidence=conf,
        text=text or '',
        error=err
    )


# ---------------- PREDICTION HISTORY PAGE ----------------
@app.route('/history')
def history():

    c = connect()

    rows = c.execute(
        '''
        SELECT id, text, label, confidence, created_at
        FROM predictions
        ORDER BY id DESC
        '''
    ).fetchall()

    c.close()

    return render_template(
        'history.html',
        rows=rows
    )


# ---------------- EVALUATION METRICS PAGE ----------------
@app.route('/metrics')
def metrics():

    import json

    p = 'reports/metrics.json'

    data = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else None

    return render_template(
        'metrics.html',
        metrics=data
    )


# ---------------- RUN APPLICATION ----------------
if __name__ == '__main__':
    app.run(debug=True)
