# password_generator.py
"""
Secure Password Generator Module
Generates cryptographically secure random passwords based on custom length inputs.
"""
import secrets

def generate_strong_password(length=14):
    """
    Generates a highly secure, random password of a given length.
    Guarantees at least one character from each major character set is present.
    """
    # Safeguard minimum length
    if length < 8:
        length = 8
        
    # Character pools
    uppercase_chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    lowercase_chars = "abcdefghijklmnopqrstuvwxyz"
    number_chars = "0123456789"
    special_chars = "!@#$%^&*()_+-=[]{}|;:',.<>?/"
    
    # 1. Guarantee at least one character from each pool is selected
    password_parts = [
        secrets.choice(uppercase_chars),
        secrets.choice(lowercase_chars),
        secrets.choice(number_chars),
        secrets.choice(special_chars)
    ]
    
    # 2. Fill the remaining length with random choices from the combined pool
    all_chars = uppercase_chars + lowercase_chars + number_chars + special_chars
    remaining_length = length - len(password_parts)
    
    for _ in range(remaining_length):
        password_parts.append(secrets.choice(all_chars))
        
    # 3. Shuffle the parts using secrets.SystemRandom() to prevent predictable positions
    secure_shuffler = secrets.SystemRandom()
    secure_shuffler.shuffle(password_parts)
    
    # Join into final string
    return "".join(password_parts)
