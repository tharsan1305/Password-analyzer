# analyzer.py
"""
ShieldVal Web - Password Strength Analyzer Logic
Evaluates structural complexity and blacklists passwords on a 0-10 score scale.
"""

def check_length(password):
    return len(password) >= 8

def check_uppercase(password):
    for char in password:
        if char.isupper():
            return True
    return False

def check_lowercase(password):
    for char in password:
        if char.islower():
            return True
    return False

def check_number(password):
    for char in password:
        if char.isdigit():
            return True
    return False

def check_special(password):
    special_characters = "!@#$%^&*()_+-=[]{}|;:',.<>?/`~"
    for char in password:
        if char in special_characters:
            return True
    return False

def check_repeated(password):
    for i in range(len(password) - 2):
        if password[i] == password[i+1] and password[i] == password[i+2]:
            return True
    return False

def check_sequential(password):
    p = password.lower()
    for i in range(len(p) - 2):
        if ord(p[i+1]) - ord(p[i]) == 1 and ord(p[i+2]) - ord(p[i+1]) == 1:
            return True
        if ord(p[i]) - ord(p[i+1]) == 1 and ord(p[i+1]) - ord(p[i+2]) == 1:
            return True
    return False

def check_common(password):
    try:
        with open("common_passwords.txt", "r") as file:
            for line in file:
                if line.strip().lower() == password.lower():
                    return True
    except FileNotFoundError:
        pass
    return False

def analyze_password(password):
    """
    Analyzes password strength and returns (score, strength_label, suggestions_list).
    Score ranges from 0 to 10.
    """
    suggestions = []
    
    # 0. Check Empty
    if not password:
        return 0, "WEAK", ["Please enter a password to start the real-time analysis."]
        
    # 1. Dictionary Check
    if check_common(password):
        return 1, "WEAK", ["CRITICAL: This is a very common password and easily guessable. Choose a unique phrase."]

    score = 0
    length = len(password)
    
    # 2. Length Check (Max 5 points)
    if length < 8:
        suggestions.append("• Make your password at least 8 characters long (12+ recommended).")
    elif 8 <= length < 12:
        score += 3
        suggestions.append("• Increase the length to 12 or more characters for stronger defense.")
    else:
        score += 5  # Optimal length
        
    # 3. Uppercase Letters (1 point)
    if check_uppercase(password):
        score += 1
    else:
        suggestions.append("• Include at least one uppercase letter (A-Z).")
        
    # 4. Lowercase Letters (1 point)
    if check_lowercase(password):
        score += 1
    else:
        suggestions.append("• Include at least one lowercase letter (a-z).")
        
    # 5. Numbers (1 point)
    if check_number(password):
        score += 1
    else:
        suggestions.append("• Include at least one numerical digit (0-9).")
        
    # 6. Special Symbols (2 points)
    if check_special(password):
        score += 2
    else:
        suggestions.append("• Include at least one special symbol (e.g., !, @, #, $, %).")
        
    # 7. Deductions for Repeating Patterns
    if check_repeated(password):
        score -= 1
        suggestions.append("• Avoid repeating characters consecutively (e.g., 'aaa').")
        
    # 8. Deductions for Sequential Runs
    if check_sequential(password):
        score -= 1
        suggestions.append("• Avoid keyboard runs or sequences (e.g., 'abc', '123').")
        
    # Keep score inside 0-10 bounds
    if score < 0:
        score = 0
    elif score > 10:
        score = 10
        
    # Rate strength
    if score <= 4:
        strength = "WEAK"
    elif 5 <= score <= 7:
        strength = "MEDIUM"
    else:
        strength = "STRONG"
        
    return score, strength, suggestions
