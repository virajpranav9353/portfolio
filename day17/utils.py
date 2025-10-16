# utils.py
import json


def display_weather_data(data):
    """
    Function to display weather data in a human-readable format.
    """
    city = data.get("name")
    temperature = data["main"]["temp"]
    weather = data["weather"][0]["description"]

    print(f"Weather in {city}:")
    print(f"Temperature: {temperature}°C")
    print(f"Condition: {weather}")


def handle_error(error):
    """
    Function to handle error while fetching data.
    """
    print(f"Error occurred: {error}")
