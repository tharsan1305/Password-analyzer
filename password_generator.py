import random
import string

def enhance_password(password):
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