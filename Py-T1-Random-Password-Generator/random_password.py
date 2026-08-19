import tkinter as tk
from tkinter import messagebox
import random
import string


def generate_password():
    try:
        length = int(length_entry.get())

        if length < 4:
            messagebox.showwarning(
                "Invalid Length",
                "Password length must be at least 4."
            )
            return

        characters = (
            string.ascii_lowercase
            + string.ascii_uppercase
            + string.digits
            + string.punctuation
        )

        password = ''.join(
            random.choice(characters)
            for _ in range(length)
        )

        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid number."
        )


def copy_password():
    password = password_entry.get()

    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        root.update()
        messagebox.showinfo(
            "Copied",
            "Password copied to clipboard!"
        )
    else:
        messagebox.showwarning(
            "No Password",
            "Generate a password first."
        )


def clear_password():
    length_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)


# Main window
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("500x350")
root.resizable(False, False)

# Title
title_label = tk.Label(
    root,
    text="Random Password Generator",
    font=("Arial", 20, "bold")
)
title_label.pack(pady=25)

# Password length
length_label = tk.Label(
    root,
    text="Enter Password Length:",
    font=("Arial", 12)
)
length_label.pack()

length_entry = tk.Entry(
    root,
    font=("Arial", 12),
    justify="center",
    width=25
)
length_entry.pack(pady=10)

# Generate button
generate_button = tk.Button(
    root,
    text="Generate Password",
    font=("Arial", 12, "bold"),
    command=generate_password
)
generate_button.pack(pady=10)

# Password display
password_label = tk.Label(
    root,
    text="Generated Password:",
    font=("Arial", 12)
)
password_label.pack(pady=5)

password_entry = tk.Entry(
    root,
    font=("Arial", 12),
    justify="center",
    width=35
)
password_entry.pack(pady=5)

# Buttons frame
button_frame = tk.Frame(root)
button_frame.pack(pady=20)

copy_button = tk.Button(
    button_frame,
    text="Copy Password",
    font=("Arial", 11),
    command=copy_password
)
copy_button.grid(row=0, column=0, padx=10)

clear_button = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 11),
    command=clear_password
)
clear_button.grid(row=0, column=1, padx=10)

# Start application
root.mainloop()