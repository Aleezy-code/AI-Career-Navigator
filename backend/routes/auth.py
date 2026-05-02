from flask import Blueprint, request, jsonify
from models.user_model import User
from database.db import db
from flask_jwt_extended import create_access_token
from werkzeug.security import generate_password_hash, check_password_hash

auth = Blueprint("auth", __name__)

@auth.route("/signup", methods=["POST"])
def signup():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"msg": "Missing JSON in request"}), 400

        if User.query.filter_by(email=data.get("email")).first():
            return jsonify({"msg": "Email already registered"}), 400
        
        if User.query.filter_by(username=data.get("username")).first():
            return jsonify({"msg": "Username already taken"}), 400

        hashed_pw = generate_password_hash(data.get("password"))
        new_user = User(
            email=data.get("email"),
            username=data.get("username"),
            password=hashed_pw
        )
        
        db.session.add(new_user)
        db.session.commit()
        
        return jsonify({"msg": "Signup successful"}), 201
    
    except Exception as e:
        print(f"Signup Error: {e}") # Terminal mein error dekhne ke liye
        return jsonify({"msg": "Server error during signup"}), 500

@auth.route("/login", methods=["POST"])
def login():
    try:
        data = request.get_json()
        user = User.query.filter_by(email=data.get("email")).first()
        
        if user and check_password_hash(user.password, data.get("password")):
            token = create_access_token(identity=str(user.id))
            return jsonify({
                "token": token,
                "user": {"username": user.username, "email": user.email}
            }), 200
        
        return jsonify({"msg": "Invalid email or password"}), 401
    except Exception as e:
        return jsonify({"msg": "Login failed", "error": str(e)}), 500