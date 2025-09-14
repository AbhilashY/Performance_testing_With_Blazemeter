from flask import Flask, jsonify, request, abort
from uuid import uuid4

app = Flask(__name__)

# In-memory "database"
USERS = {}

@app.get("/health")
def health():
    return jsonify({"status": "ok"}), 200

@app.get("/users")
def list_users():
    # Return all users as a list
    return jsonify(list(USERS.values())), 200

@app.post("/users")
def create_user():
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    email = data.get("email")
    if not name or not email:
        return jsonify({"error": "name and email are required"}), 400
    uid = str(uuid4())
    USERS[uid] = {"id": uid, "name": name, "email": email}
    return jsonify(USERS[uid]), 201

@app.get("/users/<uid>")
def get_user(uid):
    user = USERS.get(uid)
    if not user:
        abort(404)
    return jsonify(user), 200

if __name__ == "__main__":
    # For local dev only
    import os
    port = int(os.environ.get("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)
