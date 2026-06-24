# analyzer.py

def check_length(password):
    if len(password) >= 8:
        return True
    return False

def check_upper(password):
    for ch in password:
        if ch.isupper():
            return True
    return False

def check_lower(password):
    for ch in password:
        if ch.islower():
            return True
    return False

def check_number(password):
    for ch in password:
        if ch.isdigit():
            return True
    return False

def check_special(password):
    special_chars = "!@#$%^&*()_+-=[]{}|;:',.<>?/`~"
    for ch in password:
        if ch in special_chars:
            return True
    return False

def check_repeated(password):
    # Checks if there are 3 identical consecutive characters
    for i in range(len(password) - 2):
        if password[i] == password[i+1] and password[i] == password[i+2]:
            return True
    return False

def check_sequential(password):
    # Checks for a sequence of 3 characters in alphabetical/numerical order
    p = password.lower()
    for i in range(len(p) - 2):
        # Forward sequence (e.g., abc, 123)
        if ord(p[i+1]) - ord(p[i]) == 1 and ord(p[i+2]) - ord(p[i+1]) == 1:
            return True
        # Backward sequence (e.g., cba, 321)
        if ord(p[i]) - ord(p[i+1]) == 1 and ord(p[i+1]) - ord(p[i+2]) == 1:
            return True
    return False

def check_common(password):
    # Compares password against local blacklist database file
    try:
        with open("common_passwords.txt", "r") as f:
            for line in f:
                if line.strip().lower() == password.lower():
                    return True
    except:
        pass
    return False

def calculate_score(password):
    if not password:
        return 0
        
    score = 0
    # Length check (20%)
    if check_length(password):
        score += 20
        
    # Uppercase check (20%)
    if check_upper(password):
        score += 20
        
    # Lowercase check (20%)
    if check_lower(password):
        score += 20
        
    # Number check (20%)
    if check_number(password):
        score += 20
        
    # Special character check (20%)
    if check_special(password):
        score += 20
        
    # Deductions for insecure patterns
    if check_repeated(password):
        score -= 20
    if check_sequential(password):
        score -= 20
        
    # Override score for common passwords
    if check_common(password):
        score = 10
        
    # Boundary constraints
    if score < 0:
        score = 0
    if score > 100:
        score = 100
        
    return score

def get_strength(score):
    if score <= 20:
        return "Very Weak"
    elif score <= 40:
        return "Weak"
    elif score <= 60:
        return "Medium"
    elif score <= 80:
        return "Strong"
    else:
        return "Very Strong"