# main.py
"""
Password Strength Analyzer - Main Command Line Interface
"""
import sys
from analyzer import analyze_password
from password_generator import generate_strong_password

def print_banner():
    # Prints a professional cybersecurity tool ASCII banner
    print("=" * 60)
    print("            SHIELDVAL - PASSWORD SECURITY ANALYZER")
    print("             [ Cybersecurity Mini Project ]")
    print("=" * 60)

def display_results(password, score, strength, suggestions):
    # Renders a neat CLI diagnostic card
    print("\n" + "-" * 50)
    print("               DIAGNOSTIC REPORT")
    print("-" * 50)
    print(f" Password Analyzed : {password}")
    print(f" Strength Score    : {score}/7")
    
    # Format strength label output with basic visual indicators
    if strength == "STRONG":
        print(f" Security Rating   : [***] STRONG (Highly Secure)")
    elif strength == "MEDIUM":
        print(f" Security Rating   : [** ] MEDIUM (Average Strength)")
    else:
        print(f" Security Rating   : [*  ] WEAK (Vulnerable / Insecure)")
        
    print("-" * 50)
    
    # Display suggestions if they exist
    if suggestions:
        print("[!] RECOMMENDATIONS TO IMPROVE SECURITY:")
        for tip in suggestions:
            print(tip)
    else:
        print("[+] SUCCESS: No improvements needed! Your password is secure.")
    print("-" * 50 + "\n")

def main():
    while True:
        print_banner()
        print("1. Analyze a Password")
        print("2. Generate a Secure Password")
        print("3. Exit Program")
        print("=" * 60)
        
        choice = input("Select an option (1-3): ").strip()
        
        if choice == '1':
            password = input("\nEnter password to analyze: ").strip()
            if not password:
                print("\n[!] Error: Password cannot be empty!\n")
                continue
                
            # Perform analysis
            score, strength, suggestions = analyze_password(password)
            display_results(password, score, strength, suggestions)
            
            # Offer password generation if the password is not strong
            if strength != "STRONG":
                gen_choice = input("Would you like a strong password suggestion? (y/n): ").strip().lower()
                if gen_choice == 'y':
                    try:
                        length_input = input("Enter desired length (press Enter for default 14): ").strip()
                        if length_input:
                            length = int(length_input)
                        else:
                            length = 14
                    except ValueError:
                        print("[!] Invalid input. Using default length of 14.")
                        length = 14
                        
                    strong_pwd = generate_strong_password(length)
                    print("\n" + "*" * 45)
                    print(f"  [+] Generated Secure Password: {strong_pwd}")
                    print("*" * 45 + "\n")
                    
        elif choice == '2':
            try:
                length_input = input("\nEnter desired length (press Enter for default 14): ").strip()
                if length_input:
                    length = int(length_input)
                else:
                    length = 14
            except ValueError:
                print("[!] Invalid input. Using default length of 14.")
                length = 14
                
            strong_pwd = generate_strong_password(length)
            print("\n" + "*" * 45)
            print(f"  [+] Generated Secure Password: {strong_pwd}")
            print("*" * 45 + "\n")
            
        elif choice == '3':
            print("\nExiting ShieldVal. Stay secure!")
            sys.exit(0)
        else:
            print("\n[!] Invalid selection. Please choose 1, 2, or 3.\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nExiting ShieldVal. Stay secure!")
        sys.exit(0)
