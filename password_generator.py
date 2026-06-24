# password_generator.py
"""
ShieldVal Web - Secure Password Generator
Generates randomized passwords of custom length using random and string modules.
"""
import random
import string

def generate_strong_password(length=14):
    """
    Generates a secure random password of specified length.
    Guarantees the presence of at least one character from each set.
    """
    if length < 8:
        length = 8
        
    # Define pools using string module
    uppercase_pool = string.ascii_uppercase
    lowercase_pool = string.ascii_lowercase
    digit_pool = string.digits
    # A clean subset of special characters to prevent HTML/shell breaking characters
    special_pool = "!@#$%^&*()_+-=[]{}|;:,.<>?/"
    
    # 1. Guarantee at least one character from each required set is included
    password_list = [
        random.choice(uppercase_pool),
        random.choice(lowercase_pool),
        random.choice(digit_pool),
        random.choice(special_pool)
    ]
    
    # 2. Fill the remainder of the password length with random selections from the combined pool
    all_chars = uppercase_pool + lowercase_pool + digit_pool + special_pool
    remaining_length = length - len(password_list)
    
    for _ in range(remaining_length):
        password_list.append(random.choice(all_chars))
        
    # 3. Shuffle the list to make the position of the guaranteed characters unpredictable
    random.shuffle(password_list)
    
    # Join into final string
    return "".join(password_list)
