from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    file = request.files['file']

    if file.filename == '':
        return "No file selected"

    try:
        df = pd.read_csv(file)

        rows = len(df)
        columns = len(df.columns)
        missing = df.isnull().sum().sum()

        preview = df.head().to_html(
            classes='table',
            index=False
        )

        summary = df.describe().round(2).to_html(
            classes='table'
        )

        return render_template(
            'result.html',
            rows=rows,
            columns=columns,
            missing=missing,
            preview=preview,
            summary=summary
        )

    except Exception as e:
        return f"Error analyzing dataset: {e}"

if __name__ == '__main__':
    app.run(debug=True)
