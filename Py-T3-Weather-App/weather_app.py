import requests
import tkinter as tk
from tkinter import messagebox
from config import API_KEY


def get_weather():
    city = city_entry.get().strip()

    if not city:
        messagebox.showerror("Error", "Please enter a city name.")
        return

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        if response.status_code != 200:
            messagebox.showerror(
                "Error",
                data.get("message", "Unable to get weather data.")
            )
            return

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        condition = data["weather"][0]["description"].title()

        result_label.config(
            text=(
                f"📍 {city.title()}\n\n"
                f"🌡 Temperature: {temperature}°C\n"
                f"🌡 Feels Like: {feels_like}°C\n"
                f"☁ Condition: {condition}\n"
                f"💧 Humidity: {humidity}%\n"
                f"💨 Wind Speed: {wind_speed} m/s"
            )
        )

    except requests.exceptions.RequestException:
        messagebox.showerror(
            "Connection Error",
            "Could not connect to the weather service."
        )


def clear():
    city_entry.delete(0, tk.END)
    result_label.config(text="Enter a city to check the weather")


# Main window
window = tk.Tk()
window.title("Weather App")
window.geometry("500x550")
window.resizable(False, False)

title_label = tk.Label(
    window,
    text="🌤 Weather App",
    font=("Arial", 26, "bold")
)
title_label.pack(pady=25)

instruction_label = tk.Label(
    window,
    text="Enter city name",
    font=("Arial", 13)
)
instruction_label.pack()

city_entry = tk.Entry(
    window,
    font=("Arial", 14),
    width=25
)
city_entry.pack(pady=10)

search_button = tk.Button(
    window,
    text="Get Weather",
    command=get_weather,
    font=("Arial", 13, "bold"),
    width=18
)
search_button.pack(pady=15)

result_label = tk.Label(
    window,
    text="Enter a city to check the weather",
    font=("Arial", 14),
    justify="left"
)
result_label.pack(pady=30)

clear_button = tk.Button(
    window,
    text="Clear",
    command=clear,
    font=("Arial", 12),
    width=12
)
clear_button.pack(pady=10)

window.mainloop()