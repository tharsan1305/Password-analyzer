# gui.py
import tkinter as tk
from tkinter import messagebox
import webbrowser

# Import student-written logic modules
import analyzer
import entropy
import suggestions
import hashing
import database

class PasswordApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Strength Analyzer")
        self.root.geometry("520x820")
        self.root.configure(bg="white")
        
        # Initialize database
        database.create_database()
        
        # Color Palette
        self.bg_color = "white"
        self.card_color = "#f3f4f6"       # Light gray main container card
        self.green_box_color = "#ecfdf5"  # Light green highlight box
        self.green_text_color = "#047857" # Dark green text
        self.primary_blue = "#2563eb"     # Blue main button
        self.secondary_blue = "#3b82f6"   # Lighter blue save button
        self.text_color = "black"
        self.gray_text = "gray"
        
        # Bar colors
        self.red_color = "#ef4444"
        self.orange_color = "#f59e0b"
        self.green_color = "#10b981"
        
        self.create_widgets()
        self.reset_ui()
        
    def create_widgets(self):
        # 1. Title Section (Centered)
        title_lbl = tk.Label(self.root, text="Password Strength Analyzer", font=("Arial", 18, "bold"), bg=self.bg_color, fg=self.text_color)
        title_lbl.pack(pady=(15, 2))
        
        # 2. Subtitle Section
        subtitle_lbl = tk.Label(self.root, text="Cybersecurity Internship Project", font=("Arial", 10, "italic"), bg=self.bg_color, fg=self.gray_text)
        subtitle_lbl.pack(pady=(0, 10))
        
        # 3. Main Centered Card Container
        self.card = tk.Frame(self.root, bg=self.card_color, bd=1, relief="solid", padx=20, pady=15)
        self.card.pack(fill="both", expand=True, padx=25, pady=5)
        
        # Input Frame
        input_lbl = tk.Label(self.card, text="Enter Password", font=("Arial", 10, "bold"), bg=self.card_color, fg=self.text_color)
        input_lbl.pack(anchor="w", pady=(5, 2))
        
        entry_frame = tk.Frame(self.card, bg=self.card_color)
        entry_frame.pack(fill="x", pady=5)
        
        self.pass_var = tk.StringVar()
        # Bind real-time tracking to input entry
        self.pass_var.trace_add("write", self.real_time_analyze)
        
        self.pass_entry = tk.Entry(entry_frame, textvariable=self.pass_var, font=("Arial", 11), show="*", bd=1, relief="solid")
        self.pass_entry.pack(side="left", fill="x", expand=True, ipady=4, padx=(0, 5))
        
        self.show_pass_btn = tk.Button(entry_frame, text="Show", bg=self.primary_blue, fg="white", font=("Arial", 9, "bold"), command=self.toggle_password, bd=0, padx=12)
        self.show_pass_btn.pack(side="right", ipady=2)
        
        # Main Action Button (Analyze Password)
        analyze_btn = tk.Button(self.card, text="Analyze Password", bg=self.primary_blue, fg="white", font=("Arial", 10, "bold"), command=self.trigger_analysis, bd=0)
        analyze_btn.pack(fill="x", pady=10, ipady=4)
        
        # Result Section Labels
        self.strength_lbl = tk.Label(self.card, text="Strength: -", font=("Arial", 11, "bold"), bg=self.card_color, fg=self.text_color)
        self.strength_lbl.pack(anchor="w", pady=2)
        
        self.score_lbl = tk.Label(self.card, text="Score: -", font=("Arial", 11, "bold"), bg=self.card_color, fg=self.text_color)
        self.score_lbl.pack(anchor="w", pady=2)
        
        self.entropy_lbl = tk.Label(self.card, text="Entropy: -", font=("Arial", 11, "bold"), bg=self.card_color, fg=self.text_color)
        self.entropy_lbl.pack(anchor="w", pady=2)
        
        # Strength Meter (Progress bar & Percentage label side-by-side)
        meter_frame = tk.Frame(self.card, bg=self.card_color)
        meter_frame.pack(fill="x", pady=8)
        
        self.bar_width = 330
        self.canvas = tk.Canvas(meter_frame, width=self.bar_width, height=14, bg="#E5E7EB", highlightthickness=0)
        self.canvas.pack(side="left", fill="x", expand=True)
        
        self.percent_lbl = tk.Label(meter_frame, text="0%", font=("Arial", 10, "bold"), bg=self.card_color, fg=self.text_color, width=5)
        self.percent_lbl.pack(side="right", padx=(5, 0))
        
        # Suggested Password Section (Highlighted Green Box)
        tk.Label(self.card, text="Suggested Password:", font=("Arial", 10, "bold"), bg=self.card_color, fg=self.text_color).pack(anchor="w", pady=(8, 2))
        self.sug_box = tk.Label(self.card, text="-", font=("Courier", 11, "bold"), fg=self.green_text_color, bg=self.green_box_color, bd=1, relief="solid", padx=10, pady=5)
        self.sug_box.pack(fill="x", pady=5)
        
        # Password Rules Checklist Section
        tk.Label(self.card, text="Password Rules Checklist:", font=("Arial", 10, "bold"), bg=self.card_color, fg=self.text_color).pack(anchor="w", pady=(8, 2))
        
        self.rule_labels = {}
        rules = [
            ("length", "Minimum 8 characters"),
            ("upper", "Uppercase letters"),
            ("lower", "Lowercase letters"),
            ("number", "Numbers"),
            ("special", "Special symbols")
        ]
        
        for key, text in rules:
            lbl = tk.Label(self.card, text=f"• {text}", font=("Arial", 9), bg=self.card_color, fg="gray")
            lbl.pack(anchor="w", padx=10, pady=1)
            self.rule_labels[key] = lbl
            
        # Security Recommendations Section (Slight Gray Background Card Feel)
        tk.Label(self.card, text="Security Recommendations:", font=("Arial", 10, "bold"), bg=self.card_color, fg=self.text_color).pack(anchor="w", pady=(10, 2))
        self.rec_lbl = tk.Label(self.card, text="Enter a password to get safety recommendations.", font=("Arial", 9, "italic"), bg="#E5E7EB", fg=self.text_color, padx=10, pady=6, bd=0, wraplength=400, justify="left", anchor="w")
        self.rec_lbl.pack(fill="x", pady=5)
        
        # SQLite Save Button (Secondary Button Style)
        save_btn = tk.Button(self.card, text="Save Password Hash to SQLite", bg=self.secondary_blue, fg="white", font=("Arial", 10, "bold"), command=self.save_to_vault, bd=0)
        save_btn.pack(fill="x", pady=(10, 0), ipady=4)
        
        # 4. Footer Section (Centered, Small Font)
        footer_frame = tk.Frame(self.root, bg=self.bg_color)
        footer_frame.pack(fill="x", side="bottom", pady=(5, 10))
        
        divider = tk.Frame(footer_frame, height=1, bg="#E5E7EB")
        divider.pack(fill="x", padx=50, pady=5)
        
        built_lbl = tk.Label(footer_frame, text="Built by Tharsan S", font=("Arial", 9, "bold"), bg=self.bg_color, fg=self.text_color)
        built_lbl.pack()
        
        # Hyperlinks
        port_lbl = tk.Label(footer_frame, text="Portfolio: https://stharsan.onrender.com", font=("Arial", 8, "underline"), bg=self.bg_color, fg=self.primary_blue, cursor="hand2")
        port_lbl.pack(pady=1)
        port_lbl.bind("<Button-1>", lambda e: webbrowser.open_new("https://stharsan.onrender.com"))
        
        li_lbl = tk.Label(footer_frame, text="LinkedIn: https://www.linkedin.com/in/tharsan1305", font=("Arial", 8, "underline"), bg=self.bg_color, fg=self.primary_blue, cursor="hand2")
        li_lbl.pack(pady=1)
        li_lbl.bind("<Button-1>", lambda e: webbrowser.open_new("https://www.linkedin.com/in/tharsan1305"))
        
        follow_lbl = tk.Label(footer_frame, text="Follow for more updates.", font=("Arial", 9, "bold"), bg=self.bg_color, fg=self.text_color)
        follow_lbl.pack(pady=(2, 0))
        
    def toggle_password(self):
        if self.pass_entry.cget("show") == "*":
            self.pass_entry.config(show="")
            self.show_pass_btn.config(text="Hide")
        else:
            self.pass_entry.config(show="*")
            self.show_pass_btn.config(text="Show")
            
    def draw_progress_bar(self, score, strength):
        self.canvas.delete("all")
        if score <= 0:
            return
            
        # Calculate width
        fill_width = (score / 100.0) * self.bar_width
        
        # Color rules based on strength
        if strength in ["Very Weak", "Weak"]:
            color = self.red_color
        elif strength == "Medium":
            color = self.orange_color
        else:
            color = self.green_color
            
        self.canvas.create_rectangle(0, 0, fill_width, 14, fill=color, outline="")
        
    def real_time_analyze(self, *args):
        password = self.pass_var.get()
        if not password:
            self.reset_ui()
            return
            
        # 1. Run calculations
        score = analyzer.calculate_score(password)
        strength = analyzer.get_strength(score)
        entropy_val = entropy.calculate_entropy(password)
        suggestion = suggestions.suggest_password(password)
        
        # 2. Update text results
        self.score_lbl.config(text=f"Score: {score}/100")
        self.strength_lbl.config(text=f"Strength: {strength}")
        self.entropy_lbl.config(text=f"Entropy: {entropy_val} bits")
        
        # 3. Draw colored progress bar & update percentage text
        self.draw_progress_bar(score, strength)
        self.percent_lbl.config(text=f"{score}%")
        
        # 4. Update suggested password highlight box
        self.sug_box.config(text=suggestion)
        
        # 5. Update rules checklist
        self.update_checklist(password)
        
        # 6. Update security recommendations card
        self.update_recommendations(password, score, strength)
        
    def trigger_analysis(self):
        # Force a prompt warning if the user clicks Analyze on an empty field
        password = self.pass_entry.get()
        if not password:
            messagebox.showwarning("Warning", "Please enter a password first!")
            return
        self.real_time_analyze()
        
    def update_checklist(self, password):
        rules = {
            "length": (analyzer.check_length(password), "Minimum 8 characters"),
            "upper": (analyzer.check_upper(password), "Uppercase letters"),
            "lower": (analyzer.check_lower(password), "Lowercase letters"),
            "number": (analyzer.check_number(password), "Numbers"),
            "special": (analyzer.check_special(password), "Special symbols")
        }
        
        for key, (passed, text) in rules.items():
            lbl = self.rule_labels[key]
            if passed:
                lbl.config(text=f"✓ {text}", fg=self.green_color, font=("Arial", 9, "bold"))
            else:
                lbl.config(text=f"✗ {text}", fg=self.red_color, font=("Arial", 9))
                
    def update_recommendations(self, password, score, strength):
        tips = []
        if not analyzer.check_length(password):
            tips.append("• Make your password at least 8 characters long.")
        if not analyzer.check_upper(password) or not analyzer.check_lower(password):
            tips.append("• Combine both uppercase and lowercase letters.")
        if not analyzer.check_number(password) or not analyzer.check_special(password):
            tips.append("• Add digits and symbols (e.g. @, #, $, !) to boost entropy.")
        if analyzer.check_repeated(password):
            tips.append("• Avoid consecutive repeating characters (like 'aaa').")
        if analyzer.check_sequential(password):
            tips.append("• Avoid sequential run patterns (like 'abc' or '123').")
        if analyzer.check_common(password):
            tips.append("• WARNING: This is a very common password. Choose a unique phrase.")
            
        if not tips:
            # All checks passed!
            self.rec_lbl.config(
                text="✓ Excellent! Your password is secure, highly unpredictable, and ready for deployment.",
                fg=self.green_text_color,
                font=("Arial", 9, "bold")
            )
        else:
            # Join tips with newlines
            self.rec_lbl.config(
                text="\n".join(tips),
                fg=self.text_color,
                font=("Arial", 9)
            )
            
    def reset_ui(self):
        self.score_lbl.config(text="Score: -")
        self.strength_lbl.config(text="Strength: -")
        self.entropy_lbl.config(text="Entropy: -")
        self.percent_lbl.config(text="0%")
        self.canvas.delete("all")
        self.sug_box.config(text="-")
        self.rec_lbl.config(text="Enter a password to get safety recommendations.", font=("Arial", 9, "italic"), fg=self.text_color)
        
        # Reset checklist rules to default grey bullet points
        rules = [
            ("length", "Minimum 8 characters"),
            ("upper", "Uppercase letters"),
            ("lower", "Lowercase letters"),
            ("number", "Numbers"),
            ("special", "Special symbols")
        ]
        for key, text in rules:
            lbl = self.rule_labels[key]
            lbl.config(text=f"• {text}", fg="gray", font=("Arial", 9))
            
    def save_to_vault(self):
        password = self.pass_entry.get()
        if not password:
            messagebox.showwarning("Warning", "Please enter a password first!")
            return
            
        hash_value = hashing.hash_password(password)
        
        # Check database reuse prevention
        if database.check_reuse(hash_value):
            messagebox.showerror("Error", "This password has already been used.")
        else:
            database.save_password(hash_value)
            messagebox.showinfo("Success", "Password hash successfully saved to SQLite Vault!")
