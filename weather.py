import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import requests
import io
import os
from dotenv import load_dotenv
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

load_dotenv()
API_KEY = os.getenv("WEATHER_API_KEY")
if not API_KEY:
    raise Exception("Please set your WEATHER_API_KEY in .env file")

TEMP_UNIT = "C"

def get_weather_by_coords(lat, lon):
    try:
        url = f"https://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&units=metric&appid={API_KEY}"
        response = requests.get(url)
        data = response.json()
        if response.status_code != 200:
            return None
        return data
    except:
        return None

def get_weather_by_city(city):
    try:
        url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&units=metric&appid={API_KEY}"
        response = requests.get(url)
        data = response.json()
        if response.status_code != 200:
            return None
        return data
    except:
        return None

def get_icon(icon_code):
    try:
        url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
        response = requests.get(url)
        image = Image.open(io.BytesIO(response.content))
        return ImageTk.PhotoImage(image)
    except:
        return None

def convert_temp(temp):
    global TEMP_UNIT
    if TEMP_UNIT == "F":
        return round(temp * 9/5 + 32, 1)
    return round(temp, 1)

def clear_frames():
    for widget in hourly_container.winfo_children():
        widget.destroy()
    for widget in daily_container.winfo_children():
        widget.destroy()
    for widget in temp_graph_container.winfo_children():
        widget.destroy()

def display_weather(data, city_name):
    clear_frames()
    current = data["list"][0]

    temp_label.config(text=f"Temperature: {convert_temp(current['main']['temp'])} °{TEMP_UNIT}")
    desc_label.config(text=current['weather'][0]['description'].title())
    humidity_label.config(text=f"Humidity: {current['main']['humidity']}%")
    wind_label.config(text=f"Wind Speed: {current['wind']['speed']} m/s")
    city_label.config(text=city_name)

    icon = get_icon(current['weather'][0]['icon'])
    if icon:
        icon_label.config(image=icon)
        icon_label.image = icon

    for i in range(8):
        hour = data["list"][i]
        time = datetime.strptime(hour["dt_txt"], "%Y-%m-%d %H:%M:%S").strftime("%H:%M")
        temp = convert_temp(hour["main"]["temp"])
        icon = get_icon(hour["weather"][0]["icon"])

        frame = tk.Frame(hourly_container, bg="#e6f2ff", padx=5)
        frame.pack(side=tk.LEFT)

        tk.Label(frame, text=time, bg="#e6f2ff").pack()
        if icon:
            tk.Label(frame, image=icon, bg="#e6f2ff").pack()
            frame.image = icon
        tk.Label(frame, text=f"{temp}°{TEMP_UNIT}", bg="#e6f2ff").pack()

    daily_temps = []
    for i in range(0, 40, 8):
        day = data["list"][i]
        date = datetime.strptime(day["dt_txt"], "%Y-%m-%d %H:%M:%S").strftime("%A")
        temp = convert_temp(day["main"]["temp"])
        daily_temps.append(temp)
        icon = get_icon(day["weather"][0]["icon"])

        frame = tk.Frame(daily_container, bg="#fff0e6", pady=5)
        frame.pack(fill=tk.X, padx=10)

        tk.Label(frame, text=date, font=("Helvetica", 12, "bold"), bg="#fff0e6").pack(side=tk.LEFT, padx=10)
        if icon:
            tk.Label(frame, image=icon, bg="#fff0e6").pack(side=tk.LEFT)
            frame.image = icon
        tk.Label(frame, text=f"{temp}°{TEMP_UNIT}", font=("Helvetica", 12), bg="#fff0e6").pack(side=tk.LEFT, padx=10)

    fig, ax = plt.subplots(figsize=(5,2))
    ax.plot(daily_temps, marker='o', linestyle='-', color='blue')
    ax.set_xticks(range(len(daily_temps)))
    ax.set_xticklabels([datetime.strptime(data["list"][i*8]["dt_txt"], "%Y-%m-%d %H:%M:%S").strftime("%a") for i in range(5)])
    ax.set_ylabel(f"Temp °{TEMP_UNIT}")
    ax.set_title("5-Day Temp Trend")
    fig.tight_layout()
    canvas_graph = FigureCanvasTkAgg(fig, master=temp_graph_container)
    canvas_graph.draw()
    canvas_graph.get_tk_widget().pack()

    content_frame.update_idletasks()
    canvas.configure(scrollregion=canvas.bbox("all"))

def search_city():
    city = city_entry.get()
    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name")
        return

    data = get_weather_by_city(city)
    if not data:
        messagebox.showerror("Error", "City not found or API error")
        return

    display_weather(data, city.title())

def detect_location():
    try:
        response = requests.get("http://ip-api.com/json/")
        location = response.json()
        if location["status"] != "success":
            messagebox.showerror("Error", "Location not detected")
            return

        lat = location["lat"]
        lon = location["lon"]
        city_name = location["city"]

        data = get_weather_by_coords(lat, lon)
        if not data:
            messagebox.showerror("Error", "Weather fetch failed")
            return

        display_weather(data, city_name)

    except Exception as e:
        messagebox.showerror("Error", f"Location detection failed:\n{e}")

def toggle_unit():
    global TEMP_UNIT
    TEMP_UNIT = "F" if TEMP_UNIT == "C" else "C"
    if city_label.cget("text"):
        city_name = city_label.cget("text")
        search_city_name = city_entry.get() or city_name
        data = get_weather_by_city(search_city_name)
        if data:
            display_weather(data, city_name)

root = tk.Tk()
root.title("Advanced Weather App")
root.geometry("950x750")
root.minsize(650,500)
root.config(bg="#d9ecff")
root.resizable(True, True)

main_frame = tk.Frame(root)
main_frame.pack(fill=tk.BOTH, expand=1)

canvas = tk.Canvas(main_frame, bg="#d9ecff")
canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=1)

scrollbar = tk.Scrollbar(main_frame, orient=tk.VERTICAL, command=canvas.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

canvas.configure(yscrollcommand=scrollbar.set)
canvas.bind('<Configure>', lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

content_frame = tk.Frame(canvas, bg="#d9ecff")
canvas.create_window((0,0), window=content_frame, anchor="nw")

def _on_mousewheel(event):
    canvas.yview_scroll(int(-1*(event.delta/120)), "units")
canvas.bind_all("<MouseWheel>", _on_mousewheel)

tk.Label(content_frame, text="Advanced Weather App", font=("Helvetica", 24, "bold"), bg="#d9ecff").pack(pady=10)

search_frame = tk.Frame(content_frame, bg="#d9ecff")
search_frame.pack(pady=5)

city_entry = tk.Entry(search_frame, width=30, font=("Helvetica", 12))
city_entry.pack(side=tk.LEFT, padx=5)

tk.Button(search_frame, text="Search", command=search_city).pack(side=tk.LEFT, padx=5)
tk.Button(content_frame, text="Use My Location", command=detect_location).pack(pady=5)
tk.Button(content_frame, text="Toggle °C/°F", command=toggle_unit).pack(pady=5)

city_label = tk.Label(content_frame, text="", font=("Helvetica", 18, "bold"), bg="#d9ecff")
city_label.pack()

icon_label = tk.Label(content_frame, bg="#d9ecff")
icon_label.pack()

temp_label = tk.Label(content_frame, text="", font=("Helvetica", 14), bg="#d9ecff")
temp_label.pack()

desc_label = tk.Label(content_frame, text="", font=("Helvetica", 12), bg="#d9ecff")
desc_label.pack()

humidity_label = tk.Label(content_frame, text="", font=("Helvetica", 12), bg="#d9ecff")
humidity_label.pack()

wind_label = tk.Label(content_frame, text="", font=("Helvetica", 12), bg="#d9ecff")
wind_label.pack()

tk.Label(content_frame, text="Next 24 Hours (3h intervals)", font=("Helvetica", 14, "bold"), bg="#d9ecff").pack(pady=10)
hourly_container = tk.Frame(content_frame, bg="#e6f2ff")
hourly_container.pack(pady=5)

tk.Label(content_frame, text="5-Day Forecast", font=("Helvetica", 14, "bold"), bg="#d9ecff").pack(pady=10)
daily_container = tk.Frame(content_frame, bg="#fff0e6")
daily_container.pack(pady=5)

tk.Label(content_frame, text="5-Day Temperature Trend", font=("Helvetica", 14, "bold"), bg="#d9ecff").pack(pady=10)
temp_graph_container = tk.Frame(content_frame, bg="#d9ecff")
temp_graph_container.pack(pady=5)

tk.Label(content_frame, text="Data provided by OpenWeatherMap", font=("Helvetica", 8), bg="#d9ecff").pack(side="bottom", pady=10)

root.mainloop()