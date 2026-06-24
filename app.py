# app.py
"""
ShieldVal Web - Flask Backend Server
"""
from flask import Flask, render_template, request, jsonify
from analyzer import analyze_password
from password_generator import generate_strong_password

app = Flask(__name__)

@app.route("/")
def index():
    # Renders the main dashboard user interface
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check():
    # API Endpoint: Receives password and returns strength diagnostics
    data = request.get_json() or {}
    password = data.get("password", "")
    
    if not password:
        return jsonify({
            "strength": "WEAK",
            "score": 0,
            "suggestions": ["Please enter a password to analyze."]
        }), 200
        
    score, strength, suggestions = analyze_password(password)
    
    return jsonify({
        "score": score,
        "strength": strength,
        "suggestions": suggestions
    }), 200

@app.route("/generate", methods=["GET"])
def generate():
    # API Endpoint: Generates a cryptographically secure random password
    try:
        length = int(request.args.get("length", 14))
    except ValueError:
        length = 14
        
    # Restrict length boundaries
    if length < 8:
        length = 8
    elif length > 32:
        length = 32
        
    password = generate_strong_password(length)
    return jsonify({
        "password": password
    }), 200

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
