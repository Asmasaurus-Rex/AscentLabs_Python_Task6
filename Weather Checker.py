import requests

def get_weather(city):
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    try:
        geo_response = requests.get(geo_url, params=geo_params, timeout=10)
        geo_response.raise_for_status()
        geo_data = geo_response.json()

        if "results" not in geo_data:
            print("City not found! Please check the spelling.")
            return

        location = geo_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]
        city_name = location["name"]
        country = location.get("country", "Unknown")

        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m",
            "timezone": "auto"
        }

        weather_response = requests.get(weather_url, params=weather_params, timeout=10)
        weather_response.raise_for_status()
        weather_data = weather_response.json()

        current = weather_data["current"]

        # Weather code descriptions
        weather_codes = {
            0: "Clear sky",
            1: "Mainly clear",
            2: "Partly cloudy",
            3: "Overcast",
            45: "Foggy",
            48: "Depositing rime fog",
            51: "Light drizzle",
            53: "Moderate drizzle",
            55: "Dense drizzle",
            61: "Slight rain",
            63: "Moderate rain",
            65: "Heavy rain",
            71: "Slight snow",
            73: "Moderate snow",
            75: "Heavy snow",
            80: "Rain showers",
            81: "Moderate rain showers",
            82: "Violent rain showers",
            95: "Thunderstorm",
            96: "Thunderstorm with hail",
            99: "Thunderstorm with heavy hail"
        }

        condition = weather_codes.get(current["weather_code"], "Unknown condition")

        print("\n------- WEATHER REPORT -------")
        print(f"Location: {city_name}, {country}")
        print(f"Local time: {current['time']}")
        print(f"Temperature: {current['temperature_2m']} °C")
        print(f"Condition: {condition}")
        print(f"Feels like: {current['apparent_temperature']} °C")
        print(f"Humidity: {current['relative_humidity_2m']}%")
        print(f"Wind speed: {current['wind_speed_10m']} km/h")

        weather_code = current["weather_code"]

        print("\n------- WEATHER BUDDY -------")

        if weather_code == 0 or weather_code == 1:
            print("Lovely weather! A walk outdoors sounds great.")

        elif weather_code == 2 or weather_code == 3:
            print("A little cloudy, but still a good day to explore!")

        elif weather_code in [45, 48]:
            print("It's foggy! Be careful while travelling.")

        elif weather_code in [51, 53, 55, 61, 63, 65, 80, 81, 82]:
            print("Rainy weather! Don't forget your umbrella.")

        elif weather_code in [71, 73, 75]:
            print("It's snowing! Dress warmly if you're heading outside.")

        elif weather_code in [95, 96, 99]:
            print("Thunderstorm detected. It's best to stay indoors.")

        else:
            print("Check local conditions before planning outdoor activities.")

    except requests.exceptions.RequestException:
        print("Unable to connect to the weather service. Check your internet connection.")

    except (KeyError, IndexError, TypeError, ValueError):
        print("Something went wrong while processing the weather data.")


print("WELCOME TO THE LIVE WEATHER CHECKER!")

while True:

    print("\n1. Check weather")
    print("2. Compare multiple cities")
    print("3. Quit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        city = input("Enter a city name: ").strip()

        if city:
            get_weather(city)
        else:
            print("City name cannot be empty!")

    elif choice == "2":
        cities = input("Enter city names separated by commas: ")

        city_list = cities.split(",")

        for city in city_list:
            city = city.strip()

            if city:
                get_weather(city)

    elif choice == "3":
        print("Thank you for using the Weather Checker!")
        break

    else:
        print("Invalid choice! Please choose 1, 2 or 3.")

