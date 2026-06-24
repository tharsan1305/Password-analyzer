// script.js
/**
 * ShieldVal Web - Reactive Front-End Controller
 * Clean separation of concern:
 * - Real-time analysis and "Check Strength" button exclusively query the /check API to perform evaluations.
 * - "Generate Password" button exclusively queries the /generate API to create/enhance passwords.
 * - Under no circumstances does the analysis or generation flow overwrite the user's entered password.
 */

document.addEventListener("DOMContentLoaded", () => {
    // UI Elements
    const passwordInput = document.getElementById("password-input");
    const togglePasswordBtn = document.getElementById("toggle-password-btn");
    const checkStrengthBtn = document.getElementById("check-strength-btn");
    
    const strengthBadge = document.getElementById("strength-badge");
    const scoreText = document.getElementById("score-text");
    const scoreBarFill = document.getElementById("score-bar-fill");
    
    // Checklist Elements
    const ruleLength = document.getElementById("rule-length");
    const ruleUpper = document.getElementById("rule-upper");
    const ruleLower = document.getElementById("rule-lower");
    const ruleNumber = document.getElementById("rule-number");
    const ruleSpecial = document.getElementById("rule-special");
    
    // Suggestions Elements
    const suggestionsPanel = document.getElementById("suggestions-panel");
    const suggestionsList = document.getElementById("suggestions-list");
    
    // Generator Elements
    const lengthSlider = document.getElementById("length-slider");
    const lengthVal = document.getElementById("length-val");
    const generateBtn = document.getElementById("generate-btn");
    const generatedBox = document.getElementById("generated-box");
    const generatedPassword = document.getElementById("generated-password");
    const copyBtn = document.getElementById("copy-btn");

    // 1. Password Visibility Toggle
    togglePasswordBtn.addEventListener("click", () => {
        if (passwordInput.type === "password") {
            passwordInput.type = "text";
            togglePasswordBtn.textContent = "Hide";
        } else {
            passwordInput.type = "password";
            togglePasswordBtn.textContent = "Show";
        }
    });

    // 2. Real-Time Local Checklist Validation (Non-destructive)
    const evaluateLocalChecklist = (password) => {
        // Rule: Length (8+ characters)
        const hasLength = password.length >= 8;
        updateRuleStatus(ruleLength, hasLength);
        
        // Rule: Uppercase
        const hasUpper = /[A-Z]/.test(password);
        updateRuleStatus(ruleUpper, hasUpper);
        
        // Rule: Lowercase
        const hasLower = /[a-z]/.test(password);
        updateRuleStatus(ruleLower, hasLower);
        
        // Rule: Numbers
        const hasNumber = /[0-9]/.test(password);
        updateRuleStatus(ruleNumber, hasNumber);
        
        // Rule: Special characters
        const specialChars = /[!@#$%^&*()_+\-=\[\]{}|;:',.<>?/`~]/;
        const hasSpecial = specialChars.test(password);
        updateRuleStatus(ruleSpecial, hasSpecial);
    };

    const updateRuleStatus = (element, passed) => {
        if (passed) {
            element.classList.remove("item-error");
            element.classList.add("item-success");
            element.querySelector(".icon").textContent = "✓";
        } else {
            element.classList.remove("item-success");
            element.classList.add("item-error");
            element.querySelector(".icon").textContent = "✗";
        }
    };

    // 3. AJAX Server Analysis (/check Endpoint - Analysis ONLY)
    const performServerAnalysis = async (password) => {
        if (!password) {
            resetDiagnostics();
            return;
        }

        try {
            const response = await fetch("/check", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ password })
            });

            if (response.ok) {
                const data = await response.json();
                // Update UI diagnostics without touching the passwordInput value
                updateDiagnostics(data.score, data.strength, data.suggestions);
            }
        } catch (error) {
            console.error("Analysis server connection error:", error);
        }
    };

    const updateDiagnostics = (score, strength, suggestions) => {
        scoreText.textContent = `${score} / 10`;
        scoreBarFill.style.width = `${score * 10}%`;
        
        strengthBadge.className = "badge";
        scoreBarFill.className = "score-bar-fill";
        
        if (strength === "STRONG") {
            strengthBadge.classList.add("badge-strong");
            strengthBadge.textContent = "STRONG";
            scoreBarFill.classList.add("fill-strong");
        } else if (strength === "MEDIUM") {
            strengthBadge.classList.add("badge-medium");
            strengthBadge.textContent = "MEDIUM";
            scoreBarFill.classList.add("fill-medium");
        } else {
            strengthBadge.classList.add("badge-weak");
            strengthBadge.textContent = "WEAK";
            scoreBarFill.classList.add("fill-weak");
        }

        if (suggestions && suggestions.length > 0 && suggestions[0] !== "") {
            suggestionsList.innerHTML = "";
            suggestions.forEach(tip => {
                const item = document.createElement("p");
                item.textContent = tip;
                suggestionsList.appendChild(item);
            });
            suggestionsPanel.classList.remove("hidden");
        } else {
            suggestionsPanel.classList.add("hidden");
        }
    };

    const resetDiagnostics = () => {
        scoreText.textContent = "0 / 10";
        scoreBarFill.style.width = "0%";
        strengthBadge.className = "badge badge-weak";
        strengthBadge.textContent = "WEAK";
        scoreBarFill.className = "score-bar-fill fill-weak";
        suggestionsPanel.classList.add("hidden");
        
        const rules = [ruleLength, ruleUpper, ruleLower, ruleNumber, ruleSpecial];
        rules.forEach(rule => {
            rule.className = "check-item item-error";
            rule.querySelector(".icon").textContent = "✗";
        });
    };

    // Keystroke listener for fluid, reactive updates (No input alteration)
    let timeoutId;
    passwordInput.addEventListener("input", (e) => {
        const password = e.target.value;
        evaluateLocalChecklist(password);
        
        clearTimeout(timeoutId);
        timeoutId = setTimeout(() => {
            performServerAnalysis(password);
        }, 150);
    });

    // Manual "Check Strength" button listener (Calls /check)
    checkStrengthBtn.addEventListener("click", () => {
        const password = passwordInput.value;
        performServerAnalysis(password);
    });

    // 4. Slider Value Sync
    lengthSlider.addEventListener("input", (e) => {
        lengthVal.textContent = e.target.value;
    });

    // 5. AJAX Password Generator (/generate Endpoint - Generates or Enhances)
    generateBtn.addEventListener("click", async () => {
        const length = lengthSlider.value;
        const currentPassword = passwordInput.value; // Read current input to see if we should enhance it
        
        try {
            const response = await fetch("/generate", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    password: currentPassword,
                    length: parseInt(length)
                })
            });
            
            if (response.ok) {
                const data = await response.json();
                // Output to the separate generated box, keeping the input password completely unchanged
                generatedPassword.textContent = data.password;
                generatedBox.classList.remove("hidden");
            }
        } catch (error) {
            console.error("Generator server connection error:", error);
        }
    });

    // 6. Copy to Clipboard Utility
    copyBtn.addEventListener("click", () => {
        const passwordText = generatedPassword.textContent;
        navigator.clipboard.writeText(passwordText).then(() => {
            const originalText = copyBtn.textContent;
            copyBtn.textContent = "Copied!";
            copyBtn.style.backgroundColor = "#10b981";
            copyBtn.style.color = "white";
            
            setTimeout(() => {
                copyBtn.textContent = originalText;
                copyBtn.style.backgroundColor = "";
                copyBtn.style.color = "";
            }, 2000);
        }).catch(err => {
            console.error("Could not copy text: ", err);
        });
    });
});
