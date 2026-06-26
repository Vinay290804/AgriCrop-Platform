from flask import Blueprint, jsonify, request

from utils.data_store import db, insert

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.post("/register")
def register():
    payload = request.get_json(force=True)
    required = ["name", "email", "password"]
    missing = [field for field in required if not payload.get(field)]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    user = insert(
        "users",
        {
            "name": payload["name"],
            "email": payload["email"],
            "password": payload["password"],
            "role": payload.get("role", "Farmer"),
        },
    )
    return jsonify({"user": {k: v for k, v in user.items() if k != "password"}}), 201


@auth_bp.post("/login")
def login():
    payload = request.get_json(force=True)
    user = next((item for item in db["users"] if item["email"] == payload.get("email")), None)
    if not user or user["password"] != payload.get("password"):
        return jsonify({"error": "Invalid email or password"}), 401

    safe_user = {k: v for k, v in user.items() if k != "password"}
    return jsonify({"token": f"demo-token-{user['_id']}", "user": safe_user})

