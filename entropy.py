# entropy.py
import math

def calculate_entropy(password):
    if not password:
        return 0
        
    # Check what character sets are used in the password
    has_lower = False
    has_upper = False
    has_digit = False
    has_special = False
    
    special_chars = "!@#$%^&*()_+-=[]{}|;:',.<>?/`~"
    
    for ch in password:
        if ch.islower():
            has_lower = True
        elif ch.isupper():
            has_upper = True
        elif ch.isdigit():
            has_digit = True
        elif ch in special_chars:
            has_special = True
            
    # Calculate pool size (R)
    charset = 0
    if has_lower:
        charset += 26
    if has_upper:
        charset += 26
    if has_digit:
        charset += 10
    if has_special:
        charset += 32
        
    if charset == 0:
        return 0
        
    # Entropy = Length * log2(Charset)
    entropy_val = len(password) * math.log2(charset)
    
    # Return as integer bits
    return int(entropy_val)
