# ShieldVal Web: SaaS Password Strength Analyzer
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
*   **PRNG (Pseudo-Random Number Generator)**: Standard libraries (like Python's `random`) use mathematical formulas that are fast but predictable if the starting "seed" is discovered. They are insecure for cryptography.
*   **CSPRNG (Cryptographically Secure Pseudo-Random Number Generator)**: Our generator uses Python's `secrets` module, which draws entropy from system-level hardware interrupts. This makes the generated passwords mathematically unpredictable and secure against cryptographic attack.
