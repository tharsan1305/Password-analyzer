# database.py
"""
ShieldVal Web - SQLite Database Controller
Manages password hash storage and checks for reuse prevention.
"""
import sqlite3

DB_NAME = "passwords.db"

def create_database():
    """
    Initializes the SQLite database and creates the vault table if it doesn't exist.
    Stores password hashes uniquely with a timestamp.
    """
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS password_vault (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            password_hash TEXT UNIQUE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def check_reuse(password_hash):
    """
    Queries the vault to check if a specific password hash has been used before.
    Returns True if the hash exists, preventing password reuse.
    """
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT 1 FROM password_vault WHERE password_hash = ?", (password_hash,))
    result = cursor.fetchone()
    conn.close()
    return result is not None

def save_password(password_hash):
    """
    Saves a unique password hash to the SQLite vault.
    Returns True if successful, False if the hash already exists.
    """
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO password_vault (password_hash) VALUES (?)", (password_hash,))
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        conn.close()
        return False
