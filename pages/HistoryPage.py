import tkinter as tk
from tkinter import ttk

from constants import ARIAL, HISTORY_PAGE_TABLE_COLUMNS,HISTORY_PAGE_HEADER_TITLE


class HistoryPage:
    def __init__(self, database, on_city_selected):
        self.results = None
        self.database = database
        self.on_city_selected = on_city_selected

    def create_history_page(self, window):
        self.results = tk.Frame(window)
        self.results.pack(fill='both', expand=True)

        title = tk.Label(self.results, text=HISTORY_PAGE_HEADER_TITLE, font=(ARIAL, 32))
        title.pack(anchor='w', pady=(0, 15))

        table = ttk.Treeview(self.results, columns=tuple(HISTORY_PAGE_TABLE_COLUMNS),
                             show='headings', height=10)

        for name, options in HISTORY_PAGE_TABLE_COLUMNS.items():
            table.heading(name, text=name.capitalize(), anchor='w')
            table.column(name, width=options['width'], anchor=options['anchor'])

        table.tag_configure('striped', background='#e2e2e2')
        history = self.database.get_all_searches()

        for i, row in enumerate(history):
            tag = 'striped' if i % 2 else ''
            table.insert('', 'end', values=[row['city'], row['temperature'], row['description'],
                                            row['time_of_search'].strftime('%d.%m.%Y %H:%M')], tags=(tag,))

        table.bind('<<TreeviewSelect>>', self.on_history_click)
        table.pack(fill='both', expand=True)

    def on_history_click(self, event):
        selected = event.widget.selection()
        if not selected:
            return
        city = event.widget.set(selected[0], 'city')
        self.on_city_selected(city)
