# hashing.py
"""
ShieldVal Web - Cryptographic Hashing Engine
Computes one-way SHA-256 hashes of passwords for secure storage.
"""
import hashlib

def hash_password(password):
    """
    Hashes a plain-text password using the SHA-256 algorithm.
    This is a secure, one-way cryptographic hash.
    """
    return hashlib.sha256(password.encode("utf-8")).hexdigest()
