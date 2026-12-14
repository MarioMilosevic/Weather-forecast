import tkinter as tk
from tkinter import ttk
from constants import (SIDEBAR_OPTIONS, SEARCH, WEATHER_FORECAST,
                       GEOMETRY_SIZE, ARIAL, UNITS, METRIC, HISTORY,FAVORITES,
                       STATS)
from open_weather import WeatherApi
from pages.HistoryPage import HistoryPage
from pages.SearchPage import SearchPage
from pages.StatsPage import StatsPage
from pages.FavoritePage import FavoritePage
from core.db import Database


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
        self.db = Database()
        self.search_page = SearchPage(unit=self.unit, api=self.api, database=self.db)
        self.history_page = HistoryPage(database=self.db, on_city_selected=self.show_city)
        self.stats_page = StatsPage(database=self.db)
        self.favorite_page = FavoritePage(database=self.db, on_city_selected=self.show_city)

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
                               command=lambda opt=option: self.change_sidebar_option(opt))
            button.pack(fill='x', pady=10)
            self.sidebar_buttons[option] = button
        self.update_sidebar_styles()

        line = tk.Frame(self.window, width=1, bg='lightgray')
        line.pack(side='left', fill='y', padx=10)

    def create_main(self, city=None):
        if self.main is None:
            self.main = tk.Frame(self.window)
            self.main.pack(side='left', fill='both', expand=True)

        for widget in self.main.winfo_children():
            widget.destroy()

        if self.selected_sidebar_option == SEARCH:
            self.search_page.create_search_page(self.main, city)
        elif self.selected_sidebar_option == HISTORY:
            self.history_page.create_history_page(self.main)
        elif self.selected_sidebar_option == STATS:
            self.stats_page.create_stats_page(self.main)
        elif self.selected_sidebar_option == FAVORITES :
            self.favorite_page.create_favorite_page(self.main)

    def change_sidebar_option(self, option):
        self.selected_sidebar_option = option
        self.update_sidebar_styles()
        self.create_main()

    def show_city(self, city):
        self.selected_sidebar_option = SEARCH
        self.update_sidebar_styles()
        self.create_main(city)

    def update_sidebar_styles(self):
        for option, button in self.sidebar_buttons.items():
            if option == self.selected_sidebar_option:
                button.config(bg='#2563eb', fg='white', relief='sunken')
            else:
                button.config(bg='#f0f0f0', fg='black', relief='raised')


    def apply_table_style(self):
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

    def start(self):
        self.apply_table_style()
        self.create_header()
        self.create_sidebar()
        self.create_main()
        self.window.mainloop()


app = WeatherApp()

app.start()
