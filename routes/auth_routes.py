from flask import Blueprint, request, jsonify
from services.auth_service import authenticate_user

auth_bp = Blueprint("auth", __name__)

users = []

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json

    if not data or not data.get("username") or not data.get("password"):
        return jsonify({"error": "Username e password são obrigatórios"}), 400

    for user in users:
        if user["username"] == data["username"]:
            return jsonify({"error": "Usuário já existe"}), 400

    user = {
        "id": len(users) + 1,
        "username": data["username"],
        "password": data["password"]
    }

    users.append(user)

    return jsonify({"message": "Usuário criado com sucesso"}), 201

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json

    token = authenticate_user(
        data.get("username"),
        data.get("password")
    )

    if not token:
        return jsonify({"error": "Credenciais inválidas"}), 401

    return jsonify({"token": token})