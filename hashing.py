# hashing.py
import hashlib

def hash_password(password):
    # Encode and hash using SHA-256
    return hashlib.sha256(password.encode('utf-8')).hexdigest()