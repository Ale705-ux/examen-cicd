import os
from flask import Flask, jsonify

app = Flask(__name__)

MENSAJE = "App Flask desplegada con GitHub Actions - Alejandro Padilla"


@app.route("/")
def index():
    return f"<h1>{MENSAJE}</h1>"


@app.route("/health")
def health():
    return jsonify(status="ok"), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
