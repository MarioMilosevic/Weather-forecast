import tkinter as tk
from constants import ARIAL, UNITS
from modules.regex_patterns import CITY_PATTERN


class SearchPage:
    def __init__(self, unit, api):
        self.api = api
        self.unit_var = unit
        self.results = None
        self.last_city = None
        self.unit_var.trace_add('write', lambda *args: self.refresh())

    @property
    def unit(self):
        return self.unit_var.get()

    def create_search_page_header(self, window):
        header = tk.Frame(window, pady=15)
        header.pack(fill='x')
        search_label = tk.Label(header,
                                text='Input the city to get weather information',
                                font=(ARIAL, 16))
        search_label.pack(side='top', anchor='w', pady=(0,5))
        search = tk.Entry(header, font=(ARIAL, 16))
        search.pack(side='left', fill='x', expand=True, )

        def submit(event = None):
            self.search_city(search.get())

        search.bind("<Return>", submit)

        search_button = tk.Button(header, text='Search', cursor="hand2", command=submit)

        search_button.pack(side='right')

    def create_current_weather_section(self, window, info):
        current_weather = tk.Frame(window, highlightthickness=1,
                                   highlightbackground='lightgray', padx=20, pady=15)
        current_weather.pack(fill='x', pady=(15, 0))

        icon = tk.Frame(current_weather, width=80, height=80,
                        highlightthickness=1, highlightbackground='lightgray')
        icon.pack(side='left')
        icon.pack_propagate(False)
        pillow_icon = tk.Label(icon, text="Icon")
        pillow_icon.pack(expand=True)

        city_info = tk.Frame(current_weather)
        city_info.pack(side='left', padx=20)

        city_name = info['city_name']
        country = info['country']
        current_temp = info['current_temp']
        feels_like = info['feels_like']
        humidity = info['humidity']
        wind = info['wind']
        info_icon = info['icon']
        weather_description = info['weather_description']

        current = UNITS[self.unit]

        city_name_label = tk.Label(city_info, text=f"{city_name}, {country}, {current_temp:.1f} {current['temperature']}", font=(ARIAL, 24))
        city_name_label.pack(anchor='w')
        city_clouds = tk.Label(city_info, text=weather_description.capitalize(), font=(ARIAL, 12))
        city_clouds.pack(anchor='w')

        additional_info = tk.Frame(current_weather)
        additional_info.pack(side='right')


        feels_like = tk.Label(additional_info, text=f'Feels like: {feels_like} {current['temperature']}')
        feels_like.pack(anchor='w', pady=2)

        moist = tk.Label(additional_info, text=f"Humidity: {humidity}%")
        moist.pack(anchor='w', pady=2)

        wind = tk.Label(additional_info, text=f'Wind: {wind} {current['speed']}')
        wind.pack(anchor='w', pady=2)

    def search_city(self, city):
        city = city.strip()

        if not city :
            self.show_error("Enter a city name")
            return
        if not CITY_PATTERN.match(city) :
            self.show_error('City can contain only letters, spaces and hyphens')
            return

        self.last_city = city
        data = self.api.get_city_info(city)

        if not data :
            self.show_error('City not found')
            return

        searched_city = data[0]
        name = searched_city.get('name', "")
        latitude = searched_city.get("lat", 0)
        longitude = searched_city.get("lon", 0)
        country = searched_city.get("country", "")
        weather_info = self.api.get_weather_info(latitude, longitude, self.unit)
        summaries = self.api.get_daily_summary(weather_info)

        main = weather_info['list'][0]['main']
        weather = weather_info['list'][0]['weather'][0]
        wind = weather_info['list'][0]['wind']
        current_temp = main.get('temp', 0)
        feels_like = main.get('feels_like', 0)
        humidity = main.get('humidity', "")
        icon = weather.get('icon', "")
        weather_description = weather.get('description', "")
        wind_speed = wind.get('speed', 0)

        current_weather_section_info = {
            "city_name": name,
            "country": country,
            "current_temp":current_temp,
            "feels_like": feels_like,
            "humidity": humidity,
            "wind": wind_speed,
            "icon": icon,
            "weather_description": weather_description
        }

        for widget in self.results.winfo_children():
            widget.destroy()

        self.create_current_weather_section(self.results, current_weather_section_info)


        self.create_five_day_forecast_section(self.results, summaries)

    def create_action(self, window):
        actions = tk.Frame(window)
        actions.pack(fill='x', pady=10)

        self.create_chart_button(actions)
        self.create_favorites_button(actions)


    def show_error(self, message):
        for widget in self.results.winfo_children():
            widget.destroy()
        error_message = tk.Label(self.results, text=message, fg='#b4483c',
                 font=(ARIAL, 12))
        error_message.pack(anchor='w')



    def refresh(self):
        if self.last_city:
            self.search_city(self.last_city)

    def create_five_day_forecast_section(self, window, summaries):
        section = tk.Frame(window)
        section.pack(fill='x', pady=15)

        title = tk.Label(section, text='Forecast for 5 upcoming days',
                         font=(ARIAL, 16))
        title.pack(anchor='w', pady=(0, 10))

        row = tk.Frame(section)
        row.pack(fill='x')

        current = UNITS[self.unit]

        for summary in summaries:
            card = tk.Frame(row, highlightthickness=1,
                            highlightbackground='lightgray', padx=10, pady=10)
            card.pack(side='left', fill='x', expand=True, padx=5)

            day = summary['day']
            description = summary['description']
            min_temp = summary['min']
            max_temp = summary['max']

            tk.Label(card, text=f"Date: {day}").pack()
            tk.Label(card, text=description.capitalize()).pack()
            tk.Label(card, text=f"Max: {max_temp} {current['temperature']}", font=(ARIAL, 16)).pack()
            tk.Label(card, text=f"Min: {min_temp} {current['temperature']}", font=(ARIAL, 10)).pack()

    def create_chart_button(self, window):
        chart = tk.Button(window, text="Chart", cursor='hand2',
                          font=(ARIAL, 14), padx=16, pady=6)
        chart.pack(side='left', padx=(0, 10))  # 10px razmaka desno

    def create_favorites_button(self, window):
        favorites = tk.Button(window, text="Add to favorites", cursor='hand2',
                              font=(ARIAL, 14), padx=16, pady=6)
        favorites.pack(side='left')




    def create_search_page(self, window):
        self.create_search_page_header(window)
        self.results = tk.Frame(window)
        self.results.pack(fill='both', expand=True)