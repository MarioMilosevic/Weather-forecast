import tkinter as tk
from tkinter import ttk

from constants import ARIAL, HISTORY_PAGE_TABLE_COLUMNS


class HistoryPage:
    def __init__(self, database):
        self.results = None
        self.database = database

    def create_history_page(self, window):
        self.results = tk.Frame(window)
        self.results.pack(fill='both', expand=True)
        bg = window.cget('bg')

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

        title = tk.Label(self.results, text='History - last 20 searches', font=(ARIAL, 32))
        title.pack(anchor='w', pady=(0, 15))

        table = ttk.Treeview(self.results, columns=tuple(HISTORY_PAGE_TABLE_COLUMNS),
                             show='headings', height=10)

        for name, options in HISTORY_PAGE_TABLE_COLUMNS.items():
            table.heading(name, text=name.capitalize(), anchor='w')
            table.column(name, width=options['width'], anchor=options['anchor'])

        table.tag_configure('striped', background='#e2e2e2')
        history = self.database.get_all_searches()
        # [{'id': 2, 'temperature': 9, 'city': 'Kotor', 'description': 'clear sky',
        #   'time_of_search': datetime.datetime(2026, 12, 12, 18, 27, 22)}]

        for i, row in enumerate(history):
            tag = 'striped' if i % 2 else ''
            table.insert('', 'end', values=[row['city'], row['temperature'], row['description'],
                                            row['time_of_search'].strftime('%d.%m.%Y %H:%M')], tags=(tag,))

        table.bind('<Double-1>', self.on_history_click)
        table.pack(fill='both', expand=True)

    def on_history_click(self, event):
        table = event.widget
        selected = table.selection()
        if selected:
            city = table.item(selected[0])['values'][0]
            # TODO: forward city to search_page as an argument to show info for that city
            # self.create_search_page(city)
