<p align="center">
  <img src="logo.png" alt="ShieldVal Web Logo" width="500">
</p>

# ShieldVal Web: SaaS Password Strength Analyzer

![Uploading image.png…]()

### 🛡️ Cybersecurity College Project & Portfolio Showcase

ShieldVal Web is a responsive, dark-themed, SaaS-style web application built using **Python Flask**, **HTML5**, **CSS3**, and **Vanilla JavaScript**. It performs real-time password strength diagnostics, audits passwords against a blacklisted dictionary file, evaluates structural complexities, and generates high-entropy random credentials.

---

## 📁 Project Structure
```text
Password_Strength_Analyzer_Web/
│
├── app.py                   # Flask server coordinating API routes and template loaders
├── analyzer.py              # Advanced structural scoring algorithm (scales 0 to 10)
├── password_generator.py    # Random character generator using random and string modules
├── templates/
│     └── index.html         # Centered, glassmorphic layout structure
├── static/
│     ├── style.css          # Cyberpunk dark theme styles
│     └── script.js          # Handles debounced AJAX requests and reactive DOM updates
├── common_passwords.txt     # Local blacklist containing common weak passwords
├── requirements.txt         # Package dependencies
└── README.md                # Comprehensive documentation & cryptography outcomes
```

---

## 💻 Tech Stack
- **Backend**: Python 3.x, Flask
- **Frontend**: Vanilla HTML5, CSS3 (Custom Variables, Flexbox, Transitions), Vanilla JavaScript (AJAX Fetch API)
- **Design Aesthetic**: Premium Glassmorphic Cyberpunk Theme

---

## 🚀 How to Run the Application
1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Launch the Flask backend:
   ```bash
   python app.py
   ```
3. Open your browser and navigate to:
   ```text
   http://127.0.0.1:5000/
   ```

---

## 🛠️ Features
- **Real-Time AJAX Audit**: Detects keystrokes, debounces input by 150ms, and queries `/check` asynchronously via JSON POST requests.
- **Dynamic Score Progress Bar**: Renders a glowing progress bar that shifts colors (**Red** $\rightarrow$ **Orange** $\rightarrow$ **Green**) and widths smoothly based on scores.
- **Dynamic Local Checklist**: Standard rules (length, uppercase, lowercase, numbers, symbols) light up green with a **✓** or red with an **✗** instantly as you type.
- **Blacklist Dictionary Safeguard**: Cross-references passwords against `common_passwords.txt` on the server, immediately flagging compromises.
- **Secure Password Generator**: Instantly fetches a highly random password of custom length (8 to 32 characters) from the `/generate` endpoint.
- **One-Click Clipboard Copier**: Captures generated credentials to the system clipboard and displays a satisfying green "Copied!" notification.
- **Responsive Mobile Layout**: Fully optimized for mobile and desktop screens.

---

## 🎓 Learning Outcomes & Cryptography Concepts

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
*   **CSPRNG (Cryptographically Secure Pseudo-Random Number Generator)**: Our generator uses Python's `secrets` module, which draws entropy from system-level hardware interrupts. This makes the generated passwords mathematically unpredictable and secure against cryptographic attack.

---

## 🧠 PASSWORD STRENGTH ANALYZER – INTERVIEW QUESTIONS & ANSWERS

<details>
<summary><b>Click here to view Interview Questions (Cybersecurity + Flask Project)</b></summary>

---

### 🟢 BASIC QUESTIONS

### ❓ 1. What is your project about?
**Answer:**  
My project is a Password Strength Analyzer Web Application built using Flask. It evaluates user-entered passwords based on security rules like length, complexity, and patterns, and provides strength rating and suggestions. It also includes a password enhancement/generation feature and a secure database vault.

---

### ❓ 2. What technologies did you use?
**Answer:**  
Python (backend logic)  
Flask (web framework)  
HTML, CSS, JavaScript (frontend)  
SQLite (database vault)  
Hashlib (for SHA-256 cryptographic hashing)

---

### ❓ 3. What is the purpose of this project?
**Answer:**  
The purpose is to improve password security awareness and demonstrate how real systems evaluate password strength using cybersecurity rules, secure storage, and reuse audits.

---

### ❓ 4. What are the main features?
**Answer:**  
- Password strength checker  
- Score system (0–10)  
- Security checklist validation  
- Password suggestions  
- Password generator/enhancer  
- Web-based UI with Flask  
- SQLite database vault to check reuse of old passwords (SHA-256 secure hash)

---

### 🟡 INTERMEDIATE QUESTIONS

### ❓ 5. How does password strength calculation work?
**Answer:**  
The system checks:
- Length of password  
- Uppercase letters  
- Lowercase letters  
- Numbers  
- Special characters  
- Common password list (dictionary attack prevention)  
- Repeated patterns  

Each condition adds or reduces a score used to classify strength as Weak, Medium, or Strong.

---

### ❓ 6. Why did you use Flask?
**Answer:**  
Flask is lightweight, modular, and easy to use for building APIs. It connects our frontend interface with backend logic using routes like `/check`, `/generate`, and `/save`.

---

### ❓ 7. What is the role of regex in your project?
**Answer:**  
Regex is used to detect patterns like numbers, uppercase/lowercase letters, and repeated characters to validate password complexity.

---

### ❓ 8. How does frontend communicate with backend?
**Answer:**  
The frontend uses JavaScript fetch/AJAX to send data to Flask APIs and receives JSON responses without page reload.

---

### 🔴 ADVANCED QUESTIONS

### ❓ 9. What security concept does this project demonstrate?
**Answer:**  
- Password entropy  
- Secure password policy enforcement  
- Dictionary attack prevention  
- Input validation  
- Secure cryptographic hashing (SHA-256)  
- Database storage and password reuse audits  

---

### ❓ 10. What problem did you fix in your system?
**Answer:**  
Initially, password generation was triggered during analysis. I fixed it by separating routes:  
- `/check` → analysis  
- `/generate` → password creation/enhancement  
- `/save` → secure storage in SQLite database  

---

### ❓ 11. What is password entropy?
**Answer:**  
Password entropy measures randomness. Higher entropy = stronger password.

---

### ❓ 12. How do real systems store passwords?
**Answer:**  
They store hashed and salted values (not plain text passwords). Our project simulates this by hashing credentials with SHA-256 before saving to the SQLite vault.

---

### ❓ 13. Difference between hashing and encryption?
**Answer:**  
Hashing: one-way (cannot be reversed)  
Encryption: two-way (can be decrypted with key)

---

### ❓ 14. How does your generator improve security?
**Answer:**  
It ensures:
- Uppercase + lowercase  
- Numbers + symbols  
- Randomization  
- Minimum length enforcement  

---

### ❓ 15. Future improvements?
**Answer:**  
- Breach check (HaveIBeenPwned API)  
- Real-time strength meter  
- Brute-force time estimation  
- Cloud deployment  

---

### 🚀 ONE-LINE PROJECT EXPLANATION

“It is a Flask-based cybersecurity tool that analyzes password strength, prevents password reuse via SQLite, and helps users create secure passwords using real-world security rules.”

---

### ⭐ BONUS POINT (INTERVIEW IMPRESSIVE LINE)

“I also identified and fixed a bug where password generation was incorrectly triggered during analysis, improved architecture by separating APIs, and integrated a secure SQLite vault utilizing SHA-256 hashes to prevent password reuse.”

---

</details>
