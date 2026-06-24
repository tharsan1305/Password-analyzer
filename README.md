# Password Strength Analyzer
### Cybersecurity Internship Project

This is a Password Strength Analyzer application built using **Python** and **Tkinter**. It helps users evaluate how secure their passwords are, displays entropy calculations, provides a leetspeak-hardened suggestion, and securely hashes passwords into a local SQLite database to prevent reuse.

---

## Features
- **Multi-criteria Password Checks**: Evaluates password length, uppercase letters, lowercase letters, numbers, special symbols, repeated characters, sequential characters, and checks against a common password dictionary.
- **Strength Meter**: Maps the password score to visual strength levels (Very Weak, Weak, Medium, Strong, Very Strong).
- **Shannon Entropy Calculation**: Computes mathematical uncertainty in bits using the length and character set pool size.
- **AI Suggestion System**: Creates a secure, hardened suggestion of weak passwords using leetspeak replacements and padding.
- **SQLite Database Vault**: Hashes passwords using SHA-256 and logs them in a local SQLite database to enforce password reuse prevention.
- **Clean Desktop GUI**: Standard, simple, and self-contained Tkinter desktop window.

---

## File Structure
- `main.py`: The entry point launcher that runs the Tkinter desktop GUI loop.
- `gui.py`: Contains the Tkinter window layouts, frames, labels, text fields, progress bar, and button actions.
- `analyzer.py`: The validation module that performs character set checks, repeated consecutive character checks, sequential runs, and common word matching.
- `entropy.py`: Calculates Shannon entropy bits based on active character pools.
- `suggestions.py`: Generates visual security suggestions to harden weak passwords.
- `hashing.py`: Contains utility functions to hash inputs using SHA-256.
- `database.py`: Interfaces with the SQLite database (`passwords.db`) to store hashes and prevent password reuse.
- `common_passwords.txt`: The local database file containing common blacklisted passwords.

---

## How to Run the Project
Ensure you have Python installed. You do not need to install any external libraries because the application is built entirely using Python's standard library.

Simply open your terminal or command prompt inside this folder and run:
```bash
python main.py
```
This will open the desktop GUI window directly. No outputs will be printed in your command line.
