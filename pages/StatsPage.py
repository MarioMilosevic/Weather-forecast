import tkinter as tk
from constants import ARIAL


class StatsPage:
    def __init__(self):
        self.results = None

    def create_stats_page(self, window):
        title = tk.Label(window, text='Statistics', font=(ARIAL, 32))
        title.pack(anchor='w', pady=(0, 15))

        cards = tk.Frame(window)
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