from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to Analyze a Dataset Project!"

if __name__ == '__main__':
    app.run(debug=True)
