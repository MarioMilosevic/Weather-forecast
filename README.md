# Weather Forecast

A desktop weather application built with Python and Tkinter. Enter a city and the app shows the current weather and a 5-day forecast using the OpenWeatherMap API. Every search is saved to a MySQL database.

## Features
- Current weather: city and country, temperature, feels-like temperature, humidity, wind speed and description
- 5-day forecast with the lowest and highest temperature for each day
- Temperature chart (Matplotlib) with two lines, lowest and highest, and a legend
- City input validation: not empty, only letters, spaces and hyphens
- Errors (city not found, no internet connection, invalid API key) are shown in the window and never close the app
- History page with the last 20 searches; clicking a search loads the weather for that city again
- Favorite cities
- Statistics: most searched city and highest recorded temperature
- Metric / imperial units switch

## Requirements

- Python 3.12 or newer (Tkinter is included with the standard Python installer)
- A running MySQL server
- A free OpenWeatherMap API key

## Getting an API key
- Create a free account at https://openweathermap.org
- Open My API keys in your account and copy the key. A newly created key can take a short while to become active.

## Setup
1. Clone the repository and open the project folder:
```
git clone <repository-url>
cd Weather-forecast
```

2. Create a virtual environment and install the dependencies:
  ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install requests python-dotenv pymysql matplotlib
   ```

3. Create your .env file from the example and paste your API key into it:
 ```
   copy .env.example .env
   ```

   ```
   OPENWEATHER_API_KEY=your_api_key_here
   ```


4. Create the database and tables in MySQL:

  ```sql
   CREATE DATABASE `weather forecast`;
   USE `weather forecast`;

   CREATE TABLE forecast (
       id INT AUTO_INCREMENT PRIMARY KEY,
       city VARCHAR(100) NOT NULL,
       temperature FLOAT NOT NULL,
       description VARCHAR(100) NOT NULL,
       time_of_search DATETIME NOT NULL
   );

   CREATE TABLE favorites (
       id INT AUTO_INCREMENT PRIMARY KEY,
       city VARCHAR(100) NOT NULL UNIQUE,
       created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
   );
   ```

5. Check the connection settings (host, user, password, port) in core/db.py and adjust them to your MySQL server.
## Running
```
python main.py
```

## Project structure

```
constants.py                Shared constants (units, fonts, table columns)
open_weather.py             WeatherApi class: all requests to OpenWeatherMap
core/db.py                  Database class: all MySQL queries
modules/app.py              WeatherApp: main window, header and sidebar
modules/regex_patterns.py   City validation pattern
pages/SearchPage.py         Search, current weather, forecast, chart
pages/HistoryPage.py        Last 20 searches
pages/FavoritePage.py       Favorite cities
pages/StatsPage.py          Statistics
```

## Testing the error handling
- Leave the search field empty
- Search for a city that does not exist
- Disconnect from the internet and search
- Put a wrong key in .env

In each case the app shows a message in the window and keeps running.


