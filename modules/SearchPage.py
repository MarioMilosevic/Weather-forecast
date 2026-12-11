import tkinter as tk
from constants import ARIAL
from open_weather import WeatherApi



class SearchPage(WeatherApi):
    def __init__(self, unit):
        super().__init__()
        self.unit = unit
        self.results = None

    def create_search_page_header(self, window):
        header = tk.Frame(window, pady=15)
        header.pack(fill='x')
        search_label = tk.Label(header, text='Input the city to get weather information', font=(ARIAL, 16))
        search_label.pack(side='top', anchor='w', pady=(0,5))
        search = tk.Entry(header, font=(ARIAL, 16))
        search.pack(side='left', fill='x', expand=True, )

        search_button = tk.Button(header, text='Search', cursor="hand2", command=lambda : self.search_city(search.get()))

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

        print("sta je ovo",info)

        city_name = info['city_name']
        country = info['country']
        feels_like = info['feels_like']
        humidity = info['humidity']
        wind = info['wind']
        info_icon = info['icon']
        weather_description = info['weather_description']


        city_name_label = tk.Label(city_info, text=f"{city_name}, {country}", font=("Arial", 24))
        city_name_label.pack(anchor='w')
        city_clouds = tk.Label(city_info, text=weather_description, font=("Arial", 12))
        city_clouds.pack(anchor='w')

        additional_info = tk.Frame(current_weather)
        additional_info.pack(side='right')

        feels_like = tk.Label(additional_info, text=f'Feels like {feels_like} C')
        feels_like.pack(anchor='w', pady=2)

        moist = tk.Label(additional_info, text=f"Humidity {humidity}%")
        moist.pack(anchor='w', pady=2)

        wind = tk.Label(additional_info, text=f'Wind {wind} m/s')
        wind.pack(anchor='w', pady=2)

    def search_city(self, city):
        data = super().get_city_info(city)
        searched_city = data[0]
        name = searched_city.get('name', "")
        latitude = searched_city.get("lat", 0)
        longitude = searched_city.get("lon", 0)
        country = searched_city.get("country", "")
        print("unit prije",self.unit)
        weather_info = super().get_weather_info(latitude, longitude, self.unit.get())
        print("unit poslije ",self.unit)
        main = weather_info['list'][0]['main']
        print("sta odje dobijem",main)
        weather = weather_info['list'][0]['weather'][0]
        wind = weather_info['list'][0]['wind']
        current_temp = main.get('temp', 0)
        feels_like = main.get('feels_like', 0)
        min_temp = main.get('temp_min', 0)
        max_temp = main.get('temp_max', 0)
        pressure = main.get('pressure', 0)
        humidity = main.get('humidity', "")
        icon = weather.get('icon', "")
        weather_description = weather.get('description', "")
        wind_speed = wind.get('speed', 0)

        current_weather_section_info = {
            "city_name": name,
            "country": country,
            "feels_like": feels_like,
            "humidity": humidity,
            "wind": wind_speed,
            "icon": icon,
            "weather_description": weather_description
        }

        for widget in self.results.winfo_children():
            widget.destroy()

        self.create_current_weather_section(self.results, current_weather_section_info)


        #     ovdje bih napravio tipa neki dictionary, i proslijedio ga u metodu koja pravi ove stvari
        # tj, mozda bi nesto islo u ovo gore, a nesto u ovo dole to cu sutra

    def create_five_day_forecast_section(self, window):
        section = tk.Frame(window)
        section.pack(fill='x', pady=15)

        title = tk.Label(section, text='Forecast for 5 upcoming days',
                         font=(ARIAL, 16))
        title.pack(anchor='w', pady=(0, 10))

        row = tk.Frame(section)
        row.pack(fill='x')

        for _ in range(5):
            self.create_day_widget(row)

    def create_chart_button(self, window):
        chart = tk.Button(window, text="Chart", cursor='hand2',
                          font=(ARIAL, 14), padx=16, pady=6)
        chart.pack(side='left', padx=(0, 10))  # 10px razmaka desno

    def create_favorites_button(self, window):
        favorites = tk.Button(window, text="Add to favorites", cursor='hand2',
                              font=(ARIAL, 14), padx=16, pady=6)
        favorites.pack(side='left')

    def create_day_widget(self, row):
        card = tk.Frame(row, highlightthickness=1,
                        highlightbackground='lightgray', padx=10, pady=10)
        card.pack(side='left', fill='x', expand=True, padx=5)  # kao flex: 1

        tk.Label(card, text="Mon").pack()
        tk.Label(card, text="oblacno").pack()
        tk.Label(card, text="14C", font=(ARIAL, 16)).pack()
        tk.Label(card, text="6C", font=(ARIAL, 10)).pack()


    def create_search_page(self, window):
        self.create_search_page_header(window)
        self.results = tk.Frame(window)
        self.results.pack(fill='both', expand=True)