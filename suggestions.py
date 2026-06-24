# suggestions.py

def suggest_password(password):
    if not password:
        return "Password@123#"
        
    # Standard substitutions
    replacements = {
        'a': '@', 'A': '@',
        's': '$', 'S': '$',
        'o': '0', 'O': '0',
        'i': '!', 'I': '!',
        'e': '3', 'E': '3'
    }
    
    chars = []
    for ch in password:
        if ch in replacements:
            chars.append(replacements[ch])
        else:
            chars.append(ch)
            
    # Capitalize the first letter if it is an alphabet character
    if chars and chars[0].isalpha():
        chars[0] = chars[0].upper()
        
    suggestion = "".join(chars)
    
    # Simple loops to check digit and special character presence
    has_digit = False
    for ch in suggestion:
        if ch.isdigit():
            has_digit = True
            break
            
    has_special = False
    special_chars = "!@#$%^&*()_+-=[]{}|;:',.<>?/`~"
    for ch in suggestion:
        if ch in special_chars:
            has_special = True
            break
            
    # Append simple suffixes if character sets are missing
    if not has_digit:
        suggestion += "123"
    if not has_special:
        suggestion += "#"
        
    # Pad to at least 12 characters to make it secure
    if len(suggestion) < 12:
        suggestion += "X2026"
        
    return suggestion
