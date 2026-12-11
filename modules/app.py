import tkinter as tk
from tkinter import ttk
from constants import SIDEBAR_OPTIONS, TEMP_UNITS, CELSIUS, SEARCH, WEATHER_FORECAST, GEOMETRY_SIZE, ARIAL, UNITS, \
    HISTORY, STATS, SEARCH_PAGE_COLUMNS
from modules.SearchPage import SearchPage


class WeatherApp(SearchPage):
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
            super().create_search_page(self.main)
        elif self.selected_sidebar_option == HISTORY :
            self.create_history_page()
        elif self.selected_sidebar_option == STATS :
            self.create_stats_page()


    def create_action(self, window):
        actions = tk.Frame(window)
        actions.pack(fill='x', pady=10)

        self.create_chart_button(actions)
        self.create_favorites_button(actions)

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