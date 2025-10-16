# weather.py
import requests
from utils import handle_error

API_KEY = "df3bee900a2a7ac888f294d12d946745"  # Replace with your own OpenWeatherMap API key


def fetch_weather(city):
    """
    Fetch weather data from OpenWeatherMap API.
    """
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={API_KEY}"

    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for HTTP errors
        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        handle_error(e)
        return None
