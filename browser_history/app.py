"""
Flask REST API - Browser History Manager
Exposes the BrowserHistory doubly linked list through HTTP endpoints.
"""

import json
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

from history import BrowserHistory

app = Flask(__name__, static_folder="static")
CORS(app)

# Single session history (one per server process)
history = BrowserHistory()


# ------------------------------------------------------------------
# API routes
# ------------------------------------------------------------------

@app.route("/api/visit", methods=["POST"])
def visit():
    data = request.get_json(force=True)
    url = data.get("url", "").strip()
    title = data.get("title", "Untitled").strip()

    if not url:
        return jsonify({"error": "URL is required."}), 400

    state = history.visit(url, title)
    return jsonify(state)


@app.route("/api/back", methods=["POST"])
def go_back():
    return jsonify(history.back())


@app.route("/api/forward", methods=["POST"])
def go_forward():
    return jsonify(history.forward())


@app.route("/api/state", methods=["GET"])
def get_state():
    # Return current state without changing position
    return jsonify(history._state())


@app.route("/api/clear", methods=["POST"])
def clear():
    return jsonify(history.clear())


# ------------------------------------------------------------------
# Serve frontend
# ------------------------------------------------------------------

@app.route("/")
def index():
    return send_from_directory("static", "index.html")


if __name__ == "__main__":
    app.run(debug=True, port=5000)
