import requests
import tkinter as tk
from tkinter import messagebox
API_KEY = "64130ac523185481b76db290eaaf6d42"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather():
    city_raw = city_entry.get().strip()
    if not city_raw:
        messagebox.showwarning("Input Error", "Please enter a city name.")
        return

    params = {"q": city_raw, "appid": API_KEY, "units": "metric"}

    try:
        r = requests.get(BASE_URL, params=params, timeout=10)
        data = r.json()
        cod = data.get("cod", 0)
        try:
            cod = int(cod)
        except (TypeError, ValueError):
            cod = 0

        if cod != 200:
            msg = data.get("message", "Unknown error")
            messagebox.showerror("API Error", f"{msg.capitalize()}")
            result_label.config(text="")
            return

        name = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"].title()
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]

        report = (
            f"City: {name}, {country}\n"
            f"Temperature: {temp}°C\n"
            f"Condition: {desc}\n"
            f"Humidity: {humidity}%\n"
            f"Wind Speed: {wind} m/s"
        )
        result_label.config(text=report)

    except requests.exceptions.RequestException as e:
        messagebox.showerror("Network Error", f"{e}")
        result_label.config(text="")

# --- GUI ---
root = tk.Tk()
root.title("Weather App")
root.geometry("360x300")
root.resizable(False, False)

tk.Label(root, text="Weather App", font=("Arial", 16, "bold")).pack(pady=10)

city_entry = tk.Entry(root, font=("Arial", 12), justify="center")
city_entry.pack(pady=5)
city_entry.focus()

btn = tk.Button(root, text="Get Weather", font=("Arial", 12), command=get_weather)
btn.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12), justify="left")
result_label.pack(pady=15)

# Press Enter to search
root.bind("<Return>", lambda e: get_weather())

root.mainloop()
