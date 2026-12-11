import tkinter as tk
from constants import ARIAL
from open_weather import WeatherApi



class SearchPage(WeatherApi):
    def __init__(self):
        super().__init__()

    def create_search_page_header(self, window):
        header = tk.Frame(window, pady=15)
        header.pack(fill='x')
        search = tk.Entry(header, font=(ARIAL, 16))
        search.pack(side='left', fill='x', expand=True, )

        search_button = tk.Button(header, text='Search', cursor="hand2", command=lambda : self.search_city(search.get()))

        search_button.pack(side='right')

    def create_current_weather_section(self, window):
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

        city_name = tk.Label(city_info, text="Beograd, RS", font=("Arial", 24))
        city_name.pack(anchor='w')
        city_clouds = tk.Label(city_info, text="oblacno", font=("Arial", 12))
        city_clouds.pack(anchor='w')

        additional_info = tk.Frame(current_weather)
        additional_info.pack(side='right')

        feels_like = tk.Label(additional_info, text='Oseca se kao 12 C')
        feels_like.pack(anchor='w', pady=2)

        moist = tk.Label(additional_info, text="Vlaznost 68%")
        moist.pack(anchor='w', pady=2)

        wind = tk.Label(additional_info, text='Vjetar 3.4 m/s')
        wind.pack(anchor='w', pady=2)

    def search_city(self, city):
        data = super().get_city_info(city)
        searched_city = data[0]
        name = searched_city.get('name', "")
        latitude = searched_city.get("lat", 0)
        longitude = searched_city.get("lon", 0)
        country = searched_city.get("country", "")
        weather_info = super().get_weather_info(latitude, longitude)
        main = weather_info['list'][0]['main']
        weather = weather_info['list'][0]['weather'][0]
        wind = weather_info['list'][0]['wind']
        current_temp = main.get('temp', 0)
        min_temp = main.get('temp_min', 0)
        max_temp = main.get('temp_max', 0)
        pressure = main.get('pressure', 0)
        humidity = main.get('humidity', "")
        icon = weather.get('icon', "")
        weather_description = weather.get('description', "")
        wind_speed = wind.get('speed', 0)
        print('pozvalo se', searched_city)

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
        self.create_current_weather_section(window)
        self.create_five_day_forecast_section(window)
        self.create_chart_button(window)
        self.create_favorites_button(window)