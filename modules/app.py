import tkinter as tk
from constants import SIDEBAR_OPTIONS, TEMP_UNITS, CELSIUS, SEARCH, WEATHER_FORECAST, GEOMETRY_SIZE, ARIAL, UNITS, \
    HISTORY, STATS


class WeatherApp:
    def __init__(self):
        self.window = tk.Tk()
        self.window.configure(pady=10, padx=10)
        self.window.title(WEATHER_FORECAST)
        self.window.geometry(GEOMETRY_SIZE)
        self.unit = tk.StringVar(value=CELSIUS)
        self.selected_sidebar_option = SEARCH
        self.sidebar_buttons = {}


    def create_header(self):
        header = tk.Frame(self.window)
        header.pack(fill='x')
        label = tk.Label(header,
                         text=WEATHER_FORECAST,
                         font=(ARIAL, 24))
        label.pack(side='left')

        units_frame = tk.Frame(header)
        units_frame.pack(side='right')

        units_label = tk.Label(units_frame, text=UNITS, font=(ARIAL, 16))
        units_label.pack(side='left')

        for unit in TEMP_UNITS :
            radio_input = tk.Radiobutton(units_frame, variable=self.unit, value=unit)
            radio_input.pack(side='left')
            unit_label = tk.Label(units_frame,
                                  text=unit,
                                  font=(ARIAL, 24))
            unit_label.pack(side='left')

        line = tk.Frame(self.window, height=1, bg='lightgray')
        line.pack(fill='x', pady=(10, 0))

    def create_sidebar(self):
        sidebar = tk.Frame(self.window, width=220)
        sidebar.pack(side='left', fill='y')
        sidebar.pack_propagate(False)

        for option in SIDEBAR_OPTIONS:
            button = tk.Button(sidebar,
                               text=option,
                               font=(ARIAL, 12),
                               cursor="hand2",
                               command=lambda opt = option : self.change_sidebar_option(opt))
            button.pack(fill='x', pady=10)
            self.sidebar_buttons[option] = button
        self.update_sidebar_styles()

        line = tk.Frame(self.window, width=1, bg='lightgray')
        line.pack(side='left', fill='y', padx=10)


    def create_main(self):
        main = tk.Frame(self.window)
        main.pack(side='left', fill='both', expand=True)
        self.create_main_header(main)

        if self.selected_sidebar_option == SEARCH :
            self.create_current_weather_section(main)
            self.create_five_day_forecast_section(main)
            self.create_chart_button(main)
            self.create_favorites_button(main)
        elif self.selected_sidebar_option == HISTORY :
            print("treba history")
        elif self.selected_sidebar_option == STATS :
            print("treba stats")



    def create_main_header(self, window):
        main_header = tk.Frame(window, pady=15)
        main_header.pack(fill='x')
        search = tk.Entry(main_header, font=("Arial", 16))
        search.pack(side='left', fill='x', expand=True, )
        search_button = tk.Button(main_header, text='Search', cursor="hand2")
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

    def create_five_day_forecast_section(self, window):
        section = tk.Frame(window)
        section.pack(fill='x', pady=15)

        title = tk.Label(section, text='Forecast for 5 upcoming days',
                         font=("Arial", 16))
        title.pack(anchor='w', pady=(0, 10))

        row = tk.Frame(section)  # kao flex-direction: row
        row.pack(fill='x')

        for _ in range(5):
            self.create_day_widget(row)


    def create_action(self, window):
        actions = tk.Frame(window)
        actions.pack(fill='x', pady=10)

        self.create_chart_button(actions)
        self.create_favorites_button(actions)

    def create_chart_button(self, window):
        chart = tk.Button(window, text="Chart", cursor='hand2',
                          font=("Arial", 14), padx=16, pady=6)
        chart.pack(side='left', padx=(0, 10))  # 10px razmaka desno

    def create_favorites_button(self, window):
        favorites = tk.Button(window, text="Add to favorites", cursor='hand2',
                              font=("Arial", 14), padx=16, pady=6)
        favorites.pack(side='left')

    def create_day_widget(self, row):
        card = tk.Frame(row, highlightthickness=1,
                        highlightbackground='lightgray', padx=10, pady=10)
        card.pack(side='left', fill='x', expand=True, padx=5)  # kao flex: 1

        tk.Label(card, text="Mon").pack()
        tk.Label(card, text="oblacno").pack()
        tk.Label(card, text="14C", font=("Arial", 16)).pack()
        tk.Label(card, text="6C", font=("Arial", 10)).pack()

    def change_sidebar_option(self, option):
        self.selected_sidebar_option = option
        self.update_sidebar_styles()

    def update_sidebar_styles(self):
        for option, button in self.sidebar_buttons.items():
            if option == self.selected_sidebar_option:
                button.config(bg='#2563eb', fg='white', relief='sunken')
            else:
                button.config(bg='#f0f0f0', fg='black', relief='raised')


    def start(self):
        self.create_header()
        self.create_sidebar()
        self.create_main()
        self.window.mainloop()


app = WeatherApp()

app.start()