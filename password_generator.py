import random
import string

def enhance_password(password):
    """
    Smart Enhancer: improves the user's entered password by ensuring it has
    uppercase, lowercase, numbers, special characters, and a secure length.
    """
    enhanced = password

    # Ensure uppercase exists
    if not any(c.isupper() for c in enhanced):
        enhanced += random.choice(string.ascii_uppercase)

    # Ensure lowercase exists
    if not any(c.islower() for c in enhanced):
        enhanced += random.choice(string.ascii_lowercase)

    # Ensure number exists
    if not any(c.isdigit() for c in enhanced):
        enhanced += random.choice(string.digits)

    # Ensure special character exists
    special_chars = "!@#$%^&*"
    if not any(c in special_chars for c in enhanced):
        enhanced += random.choice(special_chars)

    # Strengthen length if too short
    while len(enhanced) < 12:
        enhanced += random.choice(string.ascii_letters + string.digits + special_chars)

    # Shuffle characters for better randomness
    enhanced_list = list(enhanced)
    random.shuffle(enhanced_list)
    enhanced = ''.join(enhanced_list)

    return enhanced

def generate_new_password(length=14):
    """
    Generates a brand new, highly random password of the specified length.
    """
    if length < 8:
        length = 8
        
    uppercase_pool = string.ascii_uppercase
    lowercase_pool = string.ascii_lowercase
    digit_pool = string.digits
    special_pool = "!@#$%^&*"
    
    # Guarantee at least one character from each set
    password_list = [
        random.choice(uppercase_pool),
        random.choice(lowercase_pool),
        random.choice(digit_pool),
        random.choice(special_pool)
    ]
    
    all_chars = uppercase_pool + lowercase_pool + digit_pool + special_pool
    while len(password_list) < length:
        password_list.append(random.choice(all_chars))
        
    random.shuffle(password_list)
    return "".join(password_list)