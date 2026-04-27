from flask import Flask, request, jsonify
from database import init_db
from auth import register_user, login_user

app = Flask(__name__)

init_db()

def validate_input(data):
    if not data or len(data) < 3:
        return False
    return True

@app.route('/register', methods=['POST'])
def register():
    data = request.json

    if not validate_input(data.get("username")):
        return jsonify({"error": "Invalid username"}), 400

    register_user(data["username"], data["password"])
    return jsonify({"message": "User registered"}), 201

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    user = login_user(data["username"], data["password"])

    if user:
        return jsonify({"message": "Login successful", "role": user["role"]})
    return jsonify({"error": "Invalid credentials"}), 401

@app.route('/admin', methods=['GET'])
def admin():
    role = request.args.get("role")

    if role != "admin":
        return jsonify({"error": "Unauthorized"}), 403

    return jsonify({"message": "Welcome Admin"})

@app.route('/comment', methods=['POST'])
def comment():
    user_input = request.json.get("comment")

    # XSS protection
    safe_input = user_input.replace("<", "&lt;").replace(">", "&gt;")

    return jsonify({"comment": safe_input})

if __name__ == '__main__':
    app.run(debug=True)