# ShieldVal: Password Strength Analyzer & Generator
### 🛡️ Cybersecurity College Mini-Project Submission

ShieldVal is a command-line interface (CLI) password security utility developed in Python. It evaluates password strength using strict, multi-criteria structural analysis, filters inputs against a local common password blacklist, and generates cryptographically secure random credentials.

This project is self-contained, uses only Python's standard library, and is designed to demonstrate key programming, database, and cryptographic principles during an academic viva.

---

## 📁 Project Structure
- `main.py`: The primary orchestrator running the interactive command-line interface.
- `analyzer.py`: Holds the structural analysis logic, verifying length, casing, digits, symbols, repeating patterns, and dictionary blacklisting.
- `password_generator.py`: Utilizes high-security randomness to generate custom-length credentials.
- `common_passwords.txt`: A local blacklist database containing 24 highly vulnerable passwords.

---

## 🚀 How to Run the Project
Ensure you have Python installed on your local machine. Because this project uses **standard library modules only**, there are no external dependencies to install.

1. Open your terminal or command prompt inside this directory.
2. Launch the tool using:
   ```bash
   python main.py
   ```
3. Use the interactive menu to analyze a password or generate a secure suggestion.

---

## 🛠️ Features
- **Structural Analysis Engine**: Assesses password length, uppercase letters, lowercase letters, numbers, and special symbols.
- **Dictionary Attack Safeguard**: Flags passwords immediately if they appear in a local list of common weak passwords.
- **Insecure Pattern Detection**: Decrements the security score if consecutive repeating characters are found.
- **Cryptographically Secure Generator**: Generates unpredictable credentials using high-entropy entropy pools.

---

## 🎓 Learning Outcomes & Cryptography Concepts

This project demonstrates several core concepts in cybersecurity and applied cryptography:

### 1. Information Entropy (Password Space Complexity)
Entropy measures the unpredictability of a password in bits. The mathematical formula is:
$$\text{Entropy (E)} = L \times \log_2(R)$$
Where:
*   $L$ is the length of the password.
*   $R$ is the size of the active character pool (lowercase = 26, uppercase = 26, digits = 10, symbols = 32).
By increasing the pool size and padding the length, the total search space grows exponentially, rendering brute-force attacks computationally infeasible.

### 2. Dictionary Attacks & Blacklisting
A dictionary attack is a technique where an attacker systematically tests thousands of pre-compiled common words, phrases, and previously leaked passwords. Our `common_passwords.txt` blacklist demonstrates a basic **dictionary attack safeguard**—instantly flagging common passwords even if they contain numbers or special characters.

### 3. Hashing vs. Encryption
*   **Encryption** is a two-way function. Data is encrypted using a key and can be decrypted back to plain text.
*   **Hashing** is a one-way cryptographic function (like SHA-256). It converts data into a fixed-length signature that cannot be reversed.
*   *Key Lesson*: Passwords should never be encrypted; they must always be hashed. When a user logs in, the system hashes the input and compares it to the saved hash.

### 4. PRNG vs. CSPRNG (Secure Randomness)
*   **PRNG (Pseudo-Random Number Generator)**: Standard libraries (like Python's `random`) use mathematical formulas that are fast but predictable if the starting "seed" is discovered. They are insecure for cryptography.
*   **CSPRNG (Cryptographically Secure Pseudo-Random Number Generator)**: Our generator uses Python's `secrets` module, which draws entropy from system-level hardware interrupts. This makes the generated passwords mathematically unpredictable and secure against cryptographic attack.
