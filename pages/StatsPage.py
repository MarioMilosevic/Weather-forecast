import tkinter as tk
from constants import ARIAL
from core.db import Database


class StatsPage:
    def __init__(self, database):
        self.results = None
        self.database = database

    def create_stats_page(self, window):
        title = tk.Label(window, text='Statistics', font=(ARIAL, 32))
        title.pack(anchor='w', pady=(0, 15))

        cards = tk.Frame(window)
        cards.pack(fill='x')
        cards.columnconfigure(0, weight=1, uniform='cards')  # dvije jednake kolone
        cards.columnconfigure(1, weight=1, uniform='cards')

        most_searched_city_data = self.database.get_most_searched_city()
        highest_recorded_temperature_data = self.database.get_highest_recorded_temperature()
        # {'city': 'Kotor', 'searches': 3}
        # {'city': 'Madagascar', 'temperature': 22}
        # privremeni podaci, kasnije iz baze
        self.create_stat_card(cards, 0, 'Most searched city', most_searched_city_data['city'], f"{most_searched_city_data['searches']} searches")
        self.create_stat_card(cards, 1, 'Hottest recorded temperature', f"{highest_recorded_temperature_data['temperature']} °C", highest_recorded_temperature_data['city'])

    def create_stat_card(self, window, column, label, value, details):
        card = tk.Frame(window, highlightthickness=1,
                        highlightbackground='lightgray', padx=20, pady=15)
        card.grid(row=0, column=column, sticky='nsew', padx=(0, 10) if column == 0 else 0)

        tk.Label(card, text=label, font=(ARIAL, 12)).pack(anchor='w')
        tk.Label(card, text=value, font=(ARIAL, 28)).pack(anchor='w', pady=4)
        tk.Label(card, text=details, font=(ARIAL, 12)).pack(anchor='w')