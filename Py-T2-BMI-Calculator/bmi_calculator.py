import tkinter as tk
from tkinter import messagebox


def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            messagebox.showerror(
                "Invalid Input",
                "Weight and height must be greater than 0."
            )
            return

        height_m = height / 100
        bmi = weight / (height_m ** 2)

        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal Weight"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        result_label.config(
            text=f"BMI: {bmi:.2f}\nCategory: {category}"
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter numbers only."
        )


def clear_fields():
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)
    result_label.config(text="Enter your details")


# Main window
window = tk.Tk()
window.title("BMI Calculator")
window.geometry("450x450")
window.resizable(False, False)

# Title
title = tk.Label(
    window,
    text="BMI CALCULATOR",
    font=("Arial", 24, "bold")
)
title.pack(pady=25)

# Weight
tk.Label(
    window,
    text="Weight (kg)",
    font=("Arial", 13)
).pack()

weight_entry = tk.Entry(
    window,
    font=("Arial", 13),
    width=25
)
weight_entry.pack(pady=8)

# Height
tk.Label(
    window,
    text="Height (cm)",
    font=("Arial", 13)
).pack()

height_entry = tk.Entry(
    window,
    font=("Arial", 13),
    width=25
)
height_entry.pack(pady=8)

# Calculate button
calculate_button = tk.Button(
    window,
    text="Calculate BMI",
    command=calculate_bmi,
    font=("Arial", 13, "bold"),
    width=18
)
calculate_button.pack(pady=20)

# Result
result_label = tk.Label(
    window,
    text="Enter your details",
    font=("Arial", 15, "bold")
)
result_label.pack(pady=15)


# Clear button
clear_button = tk.Button(
    window,
    text="Clear",
    command=clear_fields,
    font=("Arial", 12),
    width=12
)
clear_button.pack(pady=10)

# Start application
window.mainloop()