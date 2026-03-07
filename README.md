# OIBSIP Python Programming Internship – Task 2
## Advanced Weather App

This project was developed as part of the Python Programming Internship at Oasis Infobyte under the OIB-SIP program.

The application is a **graphical weather app** built using Python that allows users to search weather by city or detect their location automatically. It displays current conditions, hourly and 5-day forecasts, temperature trends, and weather icons, with support for Celsius/Fahrenheit conversion.

## Objective

The objective of this project is to develop a **user-friendly weather application** that can fetch real-time weather data, provide forecasts, visualize temperature trends, and handle user interactions with a graphical interface.

## Tools and Technologies Used

- Python
- Tkinter (GUI Development)
- Requests (API Calls)
- Pillow (Image Handling)
- Matplotlib (Data Visualization)
- Python-dotenv (Environment Variables)

## Features

- Graphical user interface using Tkinter
- Search weather by city or detect location automatically
- Display current weather: temperature, humidity, wind speed, description, and icon
- Hourly forecast for the next 24 hours (3-hour intervals) with icons
- 5-day forecast with daily temperatures and icons
- Temperature trend graph for 5-day forecast
- Toggle between Celsius (°C) and Fahrenheit (°F)
- Error handling for invalid input, API errors, and location detection failures

## How It Works

1. Enter a city name in the search bar or click **Use My Location**
2. The app fetches weather data from **OpenWeatherMap API**
3. Current weather is displayed including temperature, description, humidity, wind speed, and icon
4. Hourly forecasts are displayed for the next 24 hours
5. 5-day forecast and 5-day temperature trend graph are generated
6. Users can toggle between Celsius and Fahrenheit
7. Error messages appear if the city is invalid or location detection fails

## Project Structure

Advanced_Weather_App
- weather_app.py
- .env
- README.md

- `weather_app.py` – Main application code
- `.env` – Stores OpenWeatherMap API key
- `README.md` – Project documentation

## Outcome

This project demonstrates how Python can be used to create a **GUI-based weather application** that integrates **API calls, data visualization, and user interaction**. Users can track weather data interactively, view forecasts, and analyze temperature trends.

## Author

Roopesh.R  
Python Programming Intern  
Oasis Infobyte (OIB-SIP)
