# main.py
import tkinter as tk
from gui import PasswordApp

def main():
    # Basic Tkinter entry point launcher
    root = tk.Tk()
    app = PasswordApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()