import tkinter as tk
import requests
import time

def getWeather(event=None):
    city = textfield.get()
    api = "https://api.openweathermap.org/data/2.5/weather?q=" + city + "&appid=d76e2ab1d49b0e44690983eccfc1e613"
    json_data = requests.get(api).json()

    condition = json_data['weather'][0]['main']
    temp = int(json_data['main']['temp'] - 273.15)
    min_temp = int(json_data['main']['temp_min'] - 273.15)
    max_temp = int(json_data['main']['temp_max'] - 273.15)
    pressure = json_data['main']['pressure']
    humidity = json_data['main']['humidity']
    wind = json_data['wind']['speed']
    sunrise = time.strftime("%I:%M %p", time.gmtime(json_data['sys']['sunrise'] - 21600))
    sunset = time.strftime("%I:%M %p", time.gmtime(json_data['sys']['sunset'] - 21600))

    # update labels
    city_label.config(text=city.title())
    temp_label.config(text=f"{temp}°C")
    condition_label.config(text=condition)

    # Update extra details - all stacked below each other
    details_label1.config(text=f"Min: {min_temp}°C")
    details_label2.config(text=f"Max: {max_temp}°C")
    details_label3.config(text=f"Humidity: {humidity}%")
    details_label4.config(text=f"Pressure: {pressure} hPa")
    details_label5.config(text=f"Wind: {wind} m/s")
    details_label6.config(text=f"Sunrise: {sunrise}")
    details_label7.config(text=f"Sunset: {sunset}")

# ---------------- GUI ----------------
root = tk.Tk()
root.geometry("600x700")
root.title("Weather Forecast")
root.config(bg="#1E1E2E")  # dark background

# Header title
header_font = ("poppins", 20, "bold")
label_header = tk.Label(root, text="🌤 Weather Forecast App 🌤", font=header_font, bg="#3C3F4A",  # header background
    fg="white")
label_header.pack(pady=15)

# Fonts
f_large = ("Segoe UI", 40, "bold")
f_medium = ("Segoe UI", 20, "bold")
f_small = ("Segoe UI", 13)

# Search bar
textfield = tk.Entry(root, justify="center", font=f_medium, bg="#3C3F4A", fg="white", relief="flat")
textfield.pack(pady=20, ipady=8, ipadx=10, fill="x", padx=50)
textfield.bind('<Return>', getWeather)

# City name
city_label = tk.Label(root, font=("Segoe UI", 28, "bold"), bg="#1E1E2E", fg="white")
city_label.pack(pady=10)

# Temperature
temp_label = tk.Label(root, font=f_large, bg="#1E1E2E", fg="#00C8FF")
temp_label.pack()

# Condition (Cloudy, Rain, etc.)
condition_label = tk.Label(root, font=f_medium, bg="#1E1E2E", fg="lightgray")
condition_label.pack(pady=5)

# Extra details stacked vertically
details_frame = tk.Frame(root, bg="#1E1E2E")
details_frame.pack(pady=30)

details_label1 = tk.Label(details_frame, font=f_small, bg="#1E1E2E", fg="white")
details_label1.pack(pady=3)

details_label2 = tk.Label(details_frame, font=f_small, bg="#1E1E2E", fg="white")
details_label2.pack(pady=3)

details_label3 = tk.Label(details_frame, font=f_small, bg="#1E1E2E", fg="white")
details_label3.pack(pady=3)

details_label4 = tk.Label(details_frame, font=f_small, bg="#1E1E2E", fg="white")
details_label4.pack(pady=3)

details_label5 = tk.Label(details_frame, font=f_small, bg="#1E1E2E", fg="white")
details_label5.pack(pady=3)

details_label6 = tk.Label(details_frame, font=f_small, bg="#1E1E2E", fg="white")
details_label6.pack(pady=3)

details_label7 = tk.Label(details_frame, font=f_small, bg="#1E1E2E", fg="white")
details_label7.pack(pady=3)

root.mainloop()
