import tkinter as tk
from tkinter import ttk
from constants import SIDEBAR_OPTIONS, TEMP_UNITS, CELSIUS, SEARCH, WEATHER_FORECAST, GEOMETRY_SIZE, ARIAL, UNITS, \
    HISTORY, STATS, SEARCH_PAGE_COLUMNS
from open_weather import WeatherApi


class WeatherApp(WeatherApi):
    def __init__(self):
        self.window = tk.Tk()
        self.window.configure(pady=10, padx=10)
        self.window.title(WEATHER_FORECAST)
        self.window.geometry(GEOMETRY_SIZE)
        self.unit = tk.StringVar(value=CELSIUS)
        self.selected_sidebar_option = SEARCH
        self.sidebar_buttons = {}
        self.main = None
        super().__init__()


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
        if self.main is None :
            self.main = tk.Frame(self.window)
            self.main.pack(side='left', fill='both', expand=True)

        for widget in self.main.winfo_children() :
            widget.destroy()


        if self.selected_sidebar_option == SEARCH :
            self.create_search_page()
        elif self.selected_sidebar_option == HISTORY :
            self.create_history_page()
        elif self.selected_sidebar_option == STATS :
            self.create_stats_page()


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
        current_temp = main.get('temp',0)
        min_temp = main.get('temp_min',0)
        max_temp = main.get('temp_max', 0)
        pressure = main.get('pressure', 0)
        humidity = main.get('humidity', "")
        icon = weather.get('icon', "")
        weather_description = weather.get('description', "")
        wind_speed = wind.get('speed', 0)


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


    def create_action(self, window):
        actions = tk.Frame(window)
        actions.pack(fill='x', pady=10)

        self.create_chart_button(actions)
        self.create_favorites_button(actions)

    def create_search_page(self):
        self.create_search_page_header(self.main)
        self.create_current_weather_section(self.main)
        self.create_five_day_forecast_section(self.main)
        self.create_chart_button(self.main)
        self.create_favorites_button(self.main)

    def create_history_page(self):
        bg = self.window.cget('bg')

        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Treeview',
                        font=(ARIAL, 16),
                        rowheight=40,
                        background=bg,
                        fieldbackground=bg,
                        borderwidth=0)
        style.configure('Treeview.Heading',
                        font=(ARIAL, 16, 'bold'),
                        background=bg,
                        relief='flat',
                        padding=(4, 8))

        title = tk.Label(self.main, text='History - last 20 searches', font=(ARIAL, 32))
        title.pack(anchor='w', pady=(0, 15))

        table = ttk.Treeview(self.main, columns=SEARCH_PAGE_COLUMNS,
                             show='headings', height=10)

        for heading in SEARCH_PAGE_COLUMNS:
            table.heading(heading, text=heading.capitalize(), anchor='w')

        # TODO: create hash-map and do for loop
        table.column('city', width=250, anchor='w')
        table.column('temp', width=100, anchor='w')
        table.column('description', width=250, anchor='w')
        table.column('time', width=200, anchor='w')

        table.tag_configure('striped', background='#e2e2e2')
        # TODO: will be rendered from database response
        history = [
            ('Beograd', '14°C', 'oblacno', '07.12. 14:32'),
            ('Novi Sad', '12°C', 'kisa', '07.12. 14:30'),
            ('Podgorica', '17°C', 'suncano', '07.12. 11:05'),
            ('Podgorica', '17°C', 'suncano', '07.12. 11:05'),
            ('Podgorica', '17°C', 'suncano', '07.12. 11:05'),
            ('Podgorica', '17°C', 'suncano', '07.12. 11:05'),
            ('Podgorica', '17°C', 'suncano', '07.12. 11:05'),
            ('Podgorica', '17°C', 'suncano', '07.12. 11:05'),
            ('Podgorica', '17°C', 'suncano', '07.12. 11:05'),
            ('Podgorica', '17°C', 'suncano', '07.12. 11:05'),
            ('Podgorica', '17°C', 'suncano', '07.12. 11:05'),
        ]

        for i, row in enumerate(history):
            tag = 'striped' if i % 2 else ''
            table.insert('', 'end', values=row, tags=(tag,))

        table.bind('<Double-1>', self.on_history_click)
        table.pack(fill='both', expand=True )

    def on_history_click(self, event):
        table = event.widget
        selected = table.selection()
        if selected:
            city = table.item(selected[0])['values'][0]
            # TODO: forward city to search_page as an argument to show info for that city
            # self.create_search_page(city)

    def create_stats_page(self):
        title = tk.Label(self.main, text='Statistics', font=(ARIAL, 32))
        title.pack(anchor='w', pady=(0, 15))

        cards = tk.Frame(self.main)
        cards.pack(fill='x')
        cards.columnconfigure(0, weight=1, uniform='cards')  # dvije jednake kolone
        cards.columnconfigure(1, weight=1, uniform='cards')

        # privremeni podaci, kasnije iz baze
        self.create_stat_card(cards, 0, 'Most searched city', 'Beograd', '7 searches')
        self.create_stat_card(cards, 1, 'Hottest recorded temperature', '19°C', 'Podgorica, 03.12.')

    def create_stat_card(self, window, column, label, value, details):
        card = tk.Frame(window, highlightthickness=1,
                        highlightbackground='lightgray', padx=20, pady=15)
        card.grid(row=0, column=column, sticky='nsew', padx=(0, 10) if column == 0 else 0)

        tk.Label(card, text=label, font=(ARIAL, 12)).pack(anchor='w')
        tk.Label(card, text=value, font=(ARIAL, 28)).pack(anchor='w', pady=4)
        tk.Label(card, text=details, font=(ARIAL, 12)).pack(anchor='w')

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

    def change_sidebar_option(self, option):
        self.selected_sidebar_option = option
        self.update_sidebar_styles()
        self.create_main()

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