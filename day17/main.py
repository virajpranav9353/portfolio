# main.py
from weather import fetch_weather
from utils import display_weather_data


def main():
    city = input("Enter the city name: ")

    # Fetch the weather data for the entered city
    data = fetch_weather(city)

    if data:
        # Display the weather data
        display_weather_data(data)


if __name__ == "__main__":
    main()
