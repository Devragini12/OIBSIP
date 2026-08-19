Weather App

A simple Weather Application developed using Python, Tkinter, and the OpenWeather API.

Features

- Search weather by city name
- Displays current temperature
- Displays "feels like" temperature
- Shows weather condition
- Shows humidity
- Shows wind speed
- Handles invalid city names
- Handles connection errors
- Simple graphical user interface

Technologies Used

- Python
- Tkinter
- Requests
- OpenWeather API

How to Run

1. Install Python.
2. Install the required library:

pip install requests

3. Add your OpenWeather API key to "config.py":

API_KEY = "YOUR_API_KEY"

4. Run the application:

python weather_app.py

5. Enter a city name and click Get Weather.

Project Structure

Python-Programming-Task-3-Weather-App/
│
├── weather_app.py
├── config.py
├── .gitignore
└── README.md

Security

The API key is stored in "config.py", and "config.py" is excluded from GitHub using ".gitignore".

Never share your API key publicly.

Internship Task

This project was developed as part of the OASIS INFOBYTE Python Programming Internship.