# Weather App using OpenWeather API
import json
from urllib.request import urlopen
from urllib.parse import quote
from urllib.error import HTTPError, URLError

API_KEY = "ADD_YOUR_OPENWEATHER_API_KEY"

def main():
    if API_KEY == "ADD_YOUR_OPENWEATHER_API_KEY":
        print("Add your OpenWeather API key to API_KEY in main.py.")
        return

    city = input("Enter city name: ").strip()
    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={quote(city)}&appid={API_KEY}&units=metric"
    )

    try:
        with urlopen(url, timeout=15) as response:
            data = json.loads(response.read().decode("utf-8"))
        print("\n--- WEATHER REPORT ---")
        print("City:", data["name"])
        print("Temperature:", data["main"]["temp"], "°C")
        print("Feels like:", data["main"]["feels_like"], "°C")
        print("Humidity:", data["main"]["humidity"], "%")
        print("Weather:", data["weather"][0]["description"].title())
    except HTTPError as error:
        print("API error:", error.code, "- Check city name or API key.")
    except URLError:
        print("Network error. Check your internet connection.")

if __name__ == "__main__":
    main()
