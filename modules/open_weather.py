import requests
import os
from dotenv import load_dotenv
from constants import GEOCODING_API_URL, WEATHER_URL
load_dotenv()


class WeatherApi :
    geocoding_url = GEOCODING_API_URL
    weather_url = WEATHER_URL

    def __init__(self):
        self.api_key = os.getenv('WEATHER_API_KEY')


    def get_city_info(self, city, limit=5):
        try:
            response = requests.get(
                self.geocoding_url,
                params={"q":city, "limit":limit, "appid":self.api_key},
                timeout=10
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as error:
            print(f"Request failed {error}")

    def get_weather_info(self, lat, lon):
        try:
            response = requests.get(
                self.weather_url,
                params={"lat":lat, "lon":lon, "appid":self.api_key},
                timeout=10
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as error :
            print(f"Request failed {error}")


instanca = WeatherApi()

grad = instanca.get_city_info("Kotor", 1)
latitude = grad[0].get('lat', 0)
longitude = grad[0].get('lon', 0)

vrijeme = instanca.get_weather_info(latitude, longitude)
print(vrijeme)
