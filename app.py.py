import tkinter as tk
from tkinter import messagebox
import joblib

model = joblib.load("model.pkl")

def predict_price():
    try:
        area = float(area_entry.get())
        bedrooms = int(bedrooms_entry.get())
        bathrooms = int(bathrooms_entry.get())
        age = int(age_entry.get())

        prediction = model.predict([[area, bathrooms, bedrooms, age]])[0]

        result_label.config(
            text=f"Estimated Price\n₹{prediction:,.2f}"
        )

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")

window = tk.Tk()
window.title("House Price Predictor")
window.geometry("500x600")

title = tk.Label(
    window,
    text="🏠 HOUSE PRICE PREDICTOR",
    font=("Arial", 22, "bold")
)
title.pack(pady=30)

tk.Label(window, text="Area (sq ft)", font=("Arial", 12)).pack()
area_entry = tk.Entry(window, font=("Arial", 14))
area_entry.pack(pady=5)

tk.Label(window, text="Bedrooms", font=("Arial", 12)).pack(pady=(15, 0))
bedrooms_entry = tk.Entry(window, font=("Arial", 14))
bedrooms_entry.pack(pady=5)

tk.Label(window, text="Bathrooms", font=("Arial", 12)).pack(pady=(15, 0))
bathrooms_entry = tk.Entry(window, font=("Arial", 14))
bathrooms_entry.pack(pady=5)

tk.Label(window, text="House Age", font=("Arial", 12)).pack(pady=(15, 0))
age_entry = tk.Entry(window, font=("Arial", 14))
age_entry.pack(pady=5)

button = tk.Button(
    window,
    text="🔮 PREDICT PRICE",
    font=("Arial", 14, "bold"),
    command=predict_price
)
button.pack(pady=30)

result_label = tk.Label(
    window,
    text="Estimated Price\n₹0.00",
    font=("Arial", 18, "bold")
)
result_label.pack()

window.mainloop()