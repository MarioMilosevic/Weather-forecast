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

    def get_weather_info(self, lat, lon, unit):
        try:
            response = requests.get(
                self.weather_url,
                params={"lat":lat, "lon":lon, "appid":self.api_key, 'units': unit},
                timeout=10
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as error :
            print(f"Request failed {error}")

    def get_daily_summary(self, weather_info):
            days = {}
            for entry in weather_info['list']:
                date = entry['dt_txt'][:10]
                if date not in days:
                    days[date] = []
                days[date].append(entry)

            summary = []
            for date, entries in days.items():
                temps_min = [e['main']['temp_min'] for e in entries]
                temps_max = [e['main']['temp_max'] for e in entries]
                summary.append({
                    'day': date[8:10] + '.' + date[5:7] + '.',
                    'min': min(temps_min),
                    'max': max(temps_max),
                    'description': entries[len(entries) // 2]['weather'][0]['description'],
                })
            return summary[:5]



# mario = WeatherApi()
# kotor = mario.get_city_info('Kotor')
# # print("prvi",kotor)
# lattitude = kotor[0].get('lat', 0)
# longitude = kotor[0].get('lat', 0)
#
# vrijeme = mario.get_weather_info(lattitude, longitude, 'metric')
#
# print(mario.get_daily_summary(vrijeme))


