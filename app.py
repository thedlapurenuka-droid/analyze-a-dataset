from flask import Flask, render_template, request
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

app.config['UPLOAD_FOLDER'] = 'static'
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    file = request.files.get('file')

    if not file or file.filename == '':
        return "Please select a CSV file"

    if not file.filename.lower().endswith('.csv'):
        return "Please upload a CSV file only"

    try:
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
            plt.figure(figsize=(8, 5))
            numeric.hist(figsize=(10, 7))
            plt.tight_layout()

            graph = 'graph.png'
            plt.savefig(os.path.join('static', graph))
            plt.close('all')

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
