import tkinter as tk
from constants import (SIDEBAR_OPTIONS, SEARCH, WEATHER_FORECAST,
                       GEOMETRY_SIZE, ARIAL, UNITS, METRIC, HISTORY,
                       STATS, SEARCH_PAGE_COLUMNS)
from open_weather import WeatherApi
from pages.SearchPage import SearchPage
from pages.HistoryPage import HistoryPage



class WeatherApp:
    def __init__(self):
        self.window = tk.Tk()
        self.api = WeatherApi()
        self.window.configure(pady=10, padx=10)
        self.window.title(WEATHER_FORECAST)
        self.window.geometry(GEOMETRY_SIZE)
        self.unit = tk.StringVar(value=METRIC)
        self.selected_sidebar_option = SEARCH
        self.sidebar_buttons = {}
        self.main = None
        self.search_page = SearchPage(unit=self.unit, api=self.api)
        self.history_page = HistoryPage()


    def create_header(self):
        header = tk.Frame(self.window)
        header.pack(fill='x')
        label = tk.Label(header,
                         text=WEATHER_FORECAST,
                         font=(ARIAL, 24))
        label.pack(side='left')

        units_frame = tk.Frame(header)
        units_frame.pack(side='right')

        for unit, info in UNITS.items():
            radio_input = tk.Radiobutton(units_frame, text=info['label'], font=(ARIAL, 16),
                                         variable=self.unit, value=unit)
            radio_input.pack(side='left')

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
            self.search_page.create_search_page(self.main)
        elif self.selected_sidebar_option == HISTORY :
            self.history_page.create_history_page(self.main)
        elif self.selected_sidebar_option == STATS :
            self.create_stats_page()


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