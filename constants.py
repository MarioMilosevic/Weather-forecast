GEOCODING_API_URL = "http://api.openweathermap.org/geo/1.0/direct"
WEATHER_URL = "https://api.openweathermap.org/data/2.5/forecast"

SEARCH = 'Search'
HISTORY = 'History'
STATS = 'Stats'
FAVORITES = 'Favorites'

SIDEBAR_OPTIONS = (SEARCH, HISTORY, STATS, FAVORITES)

WEATHER_FORECAST = 'Weather Forecast'

CELSIUS = 'C'
FAHRENHEIT = 'F'

TEMP_UNITS = (CELSIUS, FAHRENHEIT)

METRIC = 'metric'

IMPERIAL = 'imperial'

UNITS = {
    METRIC: {'label': 'Metric', 'temperature': '°C', 'speed': 'm/s'},
    IMPERIAL: {'label': 'Imperial', 'temperature': '°F', 'speed': 'mph'},
}

GEOMETRY_SIZE = '1300x700'

ARIAL = 'Arial'

HISTORY_PAGE_TABLE_COLUMNS = {
    "city": {
        "width": 250, "anchor": "w"
    },
    "temp": {
        "width": 100, "anchor": "w"
    },
    "description": {
        "width": 250, "anchor": "w"
    },
    'time': {
        "width": 200, "anchor": 'w'
    }
}

FAVORITES_PAGE_TABLE_COLUMNS = {'city': {'width': 400, 'anchor': 'w'}}
