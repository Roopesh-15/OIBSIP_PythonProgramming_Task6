# OIBSIP Python Programming Internship – Task 2
## Advanced Weather Program

This project was developed as part of the Python Programming Internship at Oasis Infobyte under the OIB-SIP program.

The project is a **graphical weather program template** built using Python. It demonstrates how users could fetch weather data by city or detect their location automatically. It includes features such as displaying current conditions, hourly and 5-day forecasts, temperature trends, and weather icons, with support for Celsius/Fahrenheit conversion.

## Objective

The objective of this project is to develop a **user-friendly weather program** that can fetch weather data, provide forecasts, visualize temperature trends, and handle user interaction through a graphical interface. This project serves as a learning exercise in GUI design, API integration, and data visualization in Python.

## Tools and Technologies Used

- Python
- Tkinter (GUI Development)
- Requests (API Calls)
- Pillow (Image Handling)
- Matplotlib (Data Visualization)
- Python-dotenv (Environment Variables)

## Features (Planned / Demonstrated)

- Graphical user interface using Tkinter
- Search weather by city or detect location automatically
- Display current weather: temperature, humidity, wind speed, description, and icon
- Hourly forecast for the next 24 hours (3-hour intervals) with icons
- 5-day forecast with daily temperatures and icons
- Temperature trend graph for 5-day forecast
- Toggle between Celsius (°C) and Fahrenheit (°F)
- Error handling for invalid input, API errors, and location detection failures

## How It Works (Program Description)

1. User enters a city name or chooses to use location detection
2. Program fetches weather data from **OpenWeatherMap API**
3. Data is processed to display current weather and forecast information
4. Hourly and 5-day forecast data are visualized with icons and graphs
5. Users can switch between Celsius and Fahrenheit units
6. Program handles invalid inputs or API errors gracefully

## Project Structure

Advanced_Weather_Program
- weather.py
- .env
- README.md

- `weather.py` – Main program code  
- `.env` – Stores OpenWeatherMap API key  
- `README.md` – Project documentation  

## Outcome

This project demonstrates how Python **can be used to develop a GUI-based weather program** that integrates API calls, data handling, and visualization techniques. It serves as a **learning and development project**, showing how weather data can be fetched, processed, and displayed in a graphical interface.

## Author

Roopesh.R  
Python Programming Intern  
Oasis Infobyte (OIB-SIP)
