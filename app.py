from flask import Flask, website

app = Flask(__name__)

@app.route("/http://127.0.0.1:5000")
def home():
    return website("index.html")

if __name__ == "__main__":
    app.run(debug=True)
