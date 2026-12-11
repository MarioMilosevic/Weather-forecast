import tkinter as tk
from tkinter import ttk
from constants import ARIAL, SEARCH_PAGE_COLUMNS



class HistoryPage:
    def __init__(self):
        self.results = None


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

        table = ttk.Treeview(self.results, columns=SEARCH_PAGE_COLUMNS,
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