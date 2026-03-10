import os
from flask import Flask, jsonify, request
import requests
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

GITHUB_API_BASE = "https://api.github.com"
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

def github_headers():
    headers = {
        "Accept": "application/vnd.github+json"
    }
    if GITHUB_TOKEN:
        headers["Authorization"] = f"Bearer {GITHUB_TOKEN}"
    return headers


@app.route("/gists/public", methods=["GET"])
def list_public_gists():
    url = f"{GITHUB_API_BASE}/gists/public"
    response = requests.get(
        url,
        headers=github_headers(),
    )

    return jsonify(response.json()), response.status_code

@app.route("/")
def home():
    return jsonify({
        "message": "GitHub Gist Proxy API",
        "endpoints": {
            "public_gists": "/gists/public"
        }
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)