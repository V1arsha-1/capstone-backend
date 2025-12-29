from flask import Flask, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

APP_ENV = os.getenv("APP_ENV", "dev")

@app.route("/")
def home():
    return jsonify({
        "message": "Backend is running",
        "environment": APP_ENV
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "UP",
        "service": "backend",
        "environment": APP_ENV
    })

@app.route("/call-doctor")
def call_doctor():
    return jsonify({
        "message": "Doctor has been notified"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

