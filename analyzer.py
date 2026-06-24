# analyzer.py
"""
Password Strength Analyzer Logic Module
Performs structural analysis of a password and returns security scores and recommendations.
"""

def check_length(password):
    # Returns True if password has at least 8 characters
    return len(password) >= 8

def check_uppercase(password):
    # Returns True if password contains at least one uppercase letter
    for char in password:
        if char.isupper():
            return True
    return False

def check_lowercase(password):
    # Returns True if password contains at least one lowercase letter
    for char in password:
        if char.islower():
            return True
    return False

def check_number(password):
    # Returns True if password contains at least one digit
    for char in password:
        if char.isdigit():
            return True
    return False

def check_special(password):
    # Returns True if password contains at least one special character
    special_characters = "!@#$%^&*()_+-=[]{}|;:',.<>?/`~"
    for char in password:
        if char in special_characters:
            return True
    return False

def check_repeated(password):
    # Returns True if the same character repeats 3 or more times consecutively
    for i in range(len(password) - 2):
        if password[i] == password[i+1] and password[i] == password[i+2]:
            return True
    return False

def check_common(password):
    # Checks if the password exists in our common_passwords.txt blacklist
    try:
        with open("common_passwords.txt", "r") as file:
            for line in file:
                if line.strip().lower() == password.lower():
                    return True
    except FileNotFoundError:
        # Fallback if file is missing
        pass
    return False

def analyze_password(password):
    """
    Evaluates password strength and compiles suggestions.
    Returns a tuple of (score, strength_label, suggestions_list)
    """
    suggestions = []
    
    # Check if the password is empty
    if not password:
        return 0, "WEAK", ["Please enter a password to analyze."]
        
    # Check for common passwords first (Dictionary attack safeguard)
    if check_common(password):
        return 0, "WEAK", ["CRITICAL: This is a very common password and easily guessable. Choose a unique phrase."]

    score = 0
    
    # 1. Length Evaluation (Max 3 points)
    length = len(password)
    if length < 8:
        suggestions.append("• Make the password longer (minimum 8 characters required, 12+ recommended).")
    elif 8 <= length < 12:
        score += 2
        suggestions.append("• Increase the length to 12 or more characters for optimal protection.")
    else:
        score += 3  # Exceptional length (12+ chars)
        
    # 2. Uppercase Letters (1 point)
    if check_uppercase(password):
        score += 1
    else:
        suggestions.append("• Add at least one uppercase letter (A-Z).")
        
    # 3. Lowercase Letters (1 point)
    if check_lowercase(password):
        score += 1
    else:
        suggestions.append("• Add at least one lowercase letter (a-z).")
        
    # 4. Numbers (1 point)
    if check_number(password):
        score += 1
    else:
        suggestions.append("• Add at least one numerical digit (0-9).")
        
    # 5. Special Characters (1 point)
    if check_special(password):
        score += 1
    else:
        suggestions.append("• Add at least one special symbol (e.g., !, @, #, $, %).")
        
    # 6. Deductions for Insecure Patterns
    if check_repeated(password):
        score -= 1
        suggestions.append("• Avoid repeating the same character 3 or more times consecutively.")
        
    # Boundary constraints for final score (Scale of 0 to 7)
    if score < 0:
        score = 0
        
    # Determine the final strength label based on score
    if score <= 3:
        strength = "WEAK"
    elif 4 <= score <= 5:
        strength = "MEDIUM"
    else:
        strength = "STRONG"
        
    return score, strength, suggestions
