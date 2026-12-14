import tkinter as tk
from tkinter import ttk
from constants import ARIAL, FAVORITES_PAGE_TABLE_COLUMNS,FAVORITE_PAGE_HEADER_TITLE


class FavoritePage:

    def __init__(self, database, on_city_selected):
        self.database = database
        self.on_city_selected = on_city_selected

    def create_favorite_page(self, window):
        results = tk.Frame(window)
        results.pack(fill='both', expand=True)

        title = tk.Label(results, text=FAVORITE_PAGE_HEADER_TITLE, font=(ARIAL, 32))
        title.pack(anchor='w', pady=(0, 15))

        table = ttk.Treeview(results, columns=tuple(FAVORITES_PAGE_TABLE_COLUMNS),
                             show='headings', height=10)
        for name, options in FAVORITES_PAGE_TABLE_COLUMNS.items():
            table.heading(name, text=name.capitalize(), anchor='w')
            table.column(name, width=options['width'], anchor=options['anchor'])

        table.tag_configure('striped', background='#e2e2e2')
        for i, row in enumerate(self.database.get_favorite_cities()):
            tag = 'striped' if i % 2 else ''
            table.insert('', 'end', values=[row['city']], tags=(tag,))

        table.bind('<<TreeviewSelect>>', self.on_favorite_click)
        table.pack(fill='both', expand=True)

    def on_favorite_click(self, event):
        selected = event.widget.selection()
        if not selected:
            return
        city = event.widget.set(selected[0], 'city')
        self.on_city_selected(city)