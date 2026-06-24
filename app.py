# app.py
"""
ShieldVal Web - Flask Backend Server
Clean separation of concern: /check for analysis, /generate for generation/enhancement.
"""
from flask import Flask, render_template, request, jsonify
from analyzer import analyze_password
from password_generator import enhance_password, generate_new_password

app = Flask(__name__)

@app.route("/")
def index():
    # Renders the main dashboard user interface
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check():
    """
    API Endpoint: Only analyzes the password.
    Does NOT change, generate, or replace the password.
    """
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

@app.route("/generate", methods=["POST"])
def generate():
    """
    API Endpoint: Only generates or enhances a password.
    - If a password is provided, it enhances it.
    - If no password is provided, it generates a brand new secure one.
    """
    data = request.get_json() or {}
    password = data.get("password", "").strip()
    
    try:
        length = int(data.get("length", 14))
    except ValueError:
        length = 14
        
    # Restrict length boundaries
    if length < 8:
        length = 8
    elif length > 32:
        length = 32
        
    if password:
        # Smart Enhancer: improve the entered password
        result = enhance_password(password)
    else:
        # Generate a brand new secure password
        result = generate_new_password(length)
        
    return jsonify({
        "password": result
    }), 200

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
