import tkinter as tk
from tkinter import ttk, messagebox
import pyperclip

from utils import (
    generate_password,
    check_strength,
    generate_multiple,
)

from password_manager import (
    save_password,
    load_history,
    search_password,
    export_txt,
    export_csv,
)

# -------------------------
# Main Window
# -------------------------

root = tk.Tk()
root.title("Professional Password Generator")
root.geometry("750x650")
root.resizable(False, False)

# -------------------------
# Variables
# -------------------------

password_var = tk.StringVar()

length_var = tk.IntVar(value=12)

uppercase_var = tk.BooleanVar(value=True)
lowercase_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)

similar_var = tk.BooleanVar(value=False)
ambiguous_var = tk.BooleanVar(value=False)

strength_var = tk.StringVar(value="Strength : -")

# -------------------------
# Generate Password
# -------------------------

def generate():

    try:

        password = generate_password(

            length=length_var.get(),

            uppercase=uppercase_var.get(),

            lowercase=lowercase_var.get(),

            numbers=numbers_var.get(),

            symbols=symbols_var.get(),

            exclude_similar=similar_var.get(),

            exclude_ambiguous=ambiguous_var.get(),

        )

        password_var.set(password)

        strength_var.set(
            "Strength : " + check_strength(password)
        )

    except Exception as e:

        messagebox.showerror("Error", str(e))

# -------------------------
# Copy Password
# -------------------------

def copy_password():

    password = password_var.get()

    if password == "":
        messagebox.showwarning(
            "Warning",
            "Generate a password first."
        )
        return

    pyperclip.copy(password)

    messagebox.showinfo(
        "Copied",
        "Password copied to clipboard."
    )

# -------------------------
# Save Password
# -------------------------

def save():

    password = password_var.get()

    if password == "":
        messagebox.showwarning(
            "Warning",
            "Generate a password first."
        )
        return

    save_password(password)

    messagebox.showinfo(
        "Saved",
        "Password saved successfully."
    )

# -------------------------
# Generate Multiple
# -------------------------

def generate_many():

    passwords = generate_multiple(
        10,
        length=length_var.get(),
        uppercase=uppercase_var.get(),
        lowercase=lowercase_var.get(),
        numbers=numbers_var.get(),
        symbols=symbols_var.get(),
        exclude_similar=similar_var.get(),
        exclude_ambiguous=ambiguous_var.get(),
    )

    window = tk.Toplevel(root)

    window.title("Generated Passwords")

    window.geometry("500x300")

    text = tk.Text(window)

    text.pack(fill="both", expand=True)

    for pwd in passwords:
        text.insert("end", pwd + "\n")