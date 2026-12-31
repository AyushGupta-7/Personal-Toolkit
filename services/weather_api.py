import requests

class Weather:

    def get_coordinates(self, city):
        url = "https://geocoding-api.open-meteo.com/v1/search?name" 
        response = requests.get(f"{url}={city}&count=1", timeout=10)

        response.raise_for_status()
        city_data = response.json()

        return city_data

    def get_weather(self, latitude, longitude):
        response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation,wind_speed_10m", timeout=10)
        response.raise_for_status()
        weather_data = response.json()
    
        return weather_data

    def display_weather(self, city_data, weather_data):

        city = city_data["results"][0]
        weather = weather_data["current"]
        units = weather_data.get("current_units", {})
        day_status = "Day" if weather.get("is_day") == 1 else "Night"

        print("\n===== City Data =====")
        print(f"City: {city.get('name', 'N/A')}")
        print(f"Country: {city.get('country', 'N/A')}")

        print("\n===== Weather Data =====")
        print(f"Temperature: {weather['temperature_2m']} {units.get('temperature_2m', '')}")
        print(f"Feels like: {weather['apparent_temperature']} {units.get('apparent_temperature', '')}")
        print(f"Humidity: {weather['relative_humidity_2m']}{units.get('relative_humidity_2m', '')}")
        print(f"Wind speed: {weather['wind_speed_10m']} {units.get('wind_speed_10m', '')}")
        print(f"Precipitation: {weather['precipitation']} {units.get('precipitation', '')}")
        print(f"Day/Night: {day_status}")