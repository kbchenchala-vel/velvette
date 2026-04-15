from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token

auth_bp = Blueprint("auth", __name__)

# Dummy user (replace with DB later)
USER = {"username": "admin", "password": "password"}

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if data["username"] == USER["username"] and data["password"] == USER["password"]:
        token = create_access_token(identity=data["username"])
        return jsonify(access_token=token)

    return jsonify({"error": "Invalid credentials"}), 401
