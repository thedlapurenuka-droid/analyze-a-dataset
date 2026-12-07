from flask import Flask, render_template, request
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import sqlite3
import os
from datetime import datetime

app = Flask(__name__, template_folder='templates')

os.makedirs('database', exist_ok=True)
os.makedirs('static', exist_ok=True)

DATABASE = 'database/dataset_history.db'

def create_database():
    conn = sqlite3.connect(DATABASE)

    conn.execute('''
        CREATE TABLE IF NOT EXISTS dataset_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            rows INTEGER,
            columns INTEGER,
            missing INTEGER,
            upload_date TEXT
        )
    ''')

    conn.commit()
    conn.close()

create_database()


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/history')
def history():
    conn = sqlite3.connect(DATABASE)

    cursor = conn.execute(
        'SELECT * FROM dataset_history ORDER BY id DESC'
    )

    records = cursor.fetchall()

    conn.close()

    return render_template(
        'history.html',
        history=records
    )


@app.route('/analyze', methods=['POST'])
def analyze():
    file = request.files.get('file')

    if not file or file.filename == '':
        return "Please select a CSV file"

    if not file.filename.lower().endswith('.csv'):
        return "Please upload a CSV file only"

    try:
        filename = os.path.basename(file.filename)

        df = pd.read_csv(file)

        rows = len(df)
        columns = len(df.columns)
        missing = int(df.isnull().sum().sum())

        preview = df.head().to_html(
            classes='table',
            index=False
        )

        summary = df.describe().round(2).to_html(
            classes='table'
        )

        numeric = df.select_dtypes(include='number')

        graph = None

        if not numeric.empty:
            numeric.hist(figsize=(10, 7))
            plt.tight_layout()

            graph = 'graph.png'
            plt.savefig(os.path.join('static', graph))
            plt.close('all')

        conn = sqlite3.connect(DATABASE)

        conn.execute('''
            INSERT INTO dataset_history
            (filename, rows, columns, missing, upload_date)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            filename,
            rows,
            columns,
            missing,
            datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        ))

        conn.commit()
        conn.close()

        return render_template(
            'result.html',
            rows=rows,
            columns=columns,
            missing=missing,
            preview=preview,
            summary=summary,
            graph=graph
        )

    except Exception as e:
        return f"Error analyzing dataset: {e}"


if __name__ == '__main__':
    app.run(debug=True)
