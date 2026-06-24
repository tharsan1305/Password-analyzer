# database.py
import sqlite3

def create_database():
    # Connect and create the passwords table
    conn = sqlite3.connect("passwords.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS passwords (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hash TEXT UNIQUE NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def save_password(hash_value):
    try:
        conn = sqlite3.connect("passwords.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO passwords (hash) VALUES (?)", (hash_value,))
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        return False
    except:
        return False

def check_reuse(hash_value):
    conn = sqlite3.connect("passwords.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM passwords WHERE hash = ?", (hash_value,))
    result = cursor.fetchone()
    conn.close()
    return result is not None
