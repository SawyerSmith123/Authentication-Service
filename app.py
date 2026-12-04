from flask import Flask, request, jsonify
from flask_cors import CORS
import secrets

app = Flask(__name__)
CORS(app)

users = {}
tokens = {}

def error_handling(data):
    if data is None:
        return "request body must be JSON"

    elif not data.get("username") or not data.get("password"):
        return "username and password required"

    else:
        return None

@app.route("/register", methods=["POST"])
def registration():
    data = request.get_json(silent=True)

    error = error_handling(data)
    if error is not None:
        return jsonify({"status": "error", "message": error}), 400

    username = data.get("username")
    password = data.get("password")

    if username in users:
        return jsonify({"status": "error", "message": "username already taken"}), 409

    users[username] = password
    return jsonify({"status": "success", "message": "account created"})


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True)

    error = error_handling(data)
    if error is not None:
        return jsonify({"status": "error", "message": error}), 400

    username = data.get("username")
    password = data.get("password")

    if username not in users or users[username] != password:
        return jsonify({"status": "error", "message": "invalid username or password"}), 401

    token = secrets.token_hex(16)
    tokens[token] = username

    return jsonify({"status": "success", "token": token})


@app.route("/verify", methods=["POST"])
def verify():
    data = request.get_json(silent=True)
    if data is None:
        return jsonify({"status": "error", "message": "request body must be JSON"}), 400

    token = data.get("token")
    if token not in tokens:
        return jsonify({"status": "error", "message": "invalid token"}), 401

    else:
        return jsonify({"status": "success", "username": tokens[token]})

if __name__ == "__main__":
    app.run(port=5008)