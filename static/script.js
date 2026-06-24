// script.js
/**
 * ShieldVal Web - Reactive Front-End Controller
 * Manages real-time AJAX analysis, password generation, SQLite vaulting,
 * clipboard interactions, and UI animations.
 */

document.addEventListener("DOMContentLoaded", () => {
    // UI Elements
    const passwordInput = document.getElementById("password-input");
    const togglePasswordBtn = document.getElementById("toggle-password-btn");
    const checkStrengthBtn = document.getElementById("check-strength-btn");
    const saveVaultBtn = document.getElementById("save-vault-btn");
    const vaultAlert = document.getElementById("vault-alert");
    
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
        const hasLength = password.length >= 8;
        updateRuleStatus(ruleLength, hasLength);
        
        const hasUpper = /[A-Z]/.test(password);
        updateRuleStatus(ruleUpper, hasUpper);
        
        const hasLower = /[a-z]/.test(password);
        updateRuleStatus(ruleLower, hasLower);
        
        const hasNumber = /[0-9]/.test(password);
        updateRuleStatus(ruleNumber, hasNumber);
        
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
        
        // Clear any old vault alerts as the user changes their input
        hideVaultAlert();
        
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

    // 4. SQLite Vault Storage Listener (Calls /save)
    let alertTimeout;
    saveVaultBtn.addEventListener("click", async () => {
        const password = passwordInput.value;
        
        if (!password) {
            showVaultAlert("Security Alert: Please enter a password to save!", "error");
            return;
        }
        
        try {
            const response = await fetch("/save", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ password })
            });
            
            if (response.ok) {
                const data = await response.json();
                showVaultAlert(data.message, data.status);
            } else {
                showVaultAlert("SYSTEM ERROR: Failed to save password.", "error");
            }
        } catch (error) {
            console.error("Vault server connection error:", error);
            showVaultAlert("NETWORK ERROR: Could not connect to vault database.", "error");
        }
    });

    const showVaultAlert = (message, status) => {
        vaultAlert.textContent = message;
        vaultAlert.className = "vault-alert"; // Reset classes
        
        if (status === "success") {
            vaultAlert.classList.add("alert-success");
        } else {
            vaultAlert.classList.add("alert-error");
        }
        
        vaultAlert.classList.remove("hidden");
        
        // Auto-fade alert after 4 seconds
        clearTimeout(alertTimeout);
        alertTimeout = setTimeout(() => {
            hideVaultAlert();
        }, 4000);
    };

    const hideVaultAlert = () => {
        vaultAlert.classList.add("hidden");
    };

    // 5. Slider Value Sync
    lengthSlider.addEventListener("input", (e) => {
        lengthVal.textContent = e.target.value;
    });

    // 6. AJAX Password Generator (/generate Endpoint - Generates or Enhances)
    generateBtn.addEventListener("click", async () => {
        const length = lengthSlider.value;
        const currentPassword = passwordInput.value; 
        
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
                generatedPassword.textContent = data.password;
                generatedBox.classList.remove("hidden");
            }
        } catch (error) {
            console.error("Generator server connection error:", error);
        }
    });

    // 7. Copy to Clipboard Utility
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
