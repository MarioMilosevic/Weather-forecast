import tkinter as tk
from textwrap import fill

from constants import SIDEBAR_OPTIONS, TEMP_UNITS, CELSIUS, SEARCH, WEATHER_FORECAST, GEOMETRY_SIZE, ARIAL, UNITS

class WeatherApp:
    def __init__(self):
        self.window = tk.Tk()
        self.window.configure(pady=10, padx=10)
        self.window.title(WEATHER_FORECAST)
        self.window.geometry(GEOMETRY_SIZE)
        self.unit = tk.StringVar(value=CELSIUS)
        self.selected_sidebar_option = SEARCH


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
        sidebar = tk.Frame(self.window, width=400)
        sidebar.pack(side='left', fill='y')
        sidebar.pack_propagate(False)

        for option in SIDEBAR_OPTIONS:
            label = tk.Button(sidebar, text=option, font=(ARIAL, 12), cursor="hand2")
            label.pack(fill='x', pady=10)
        line = tk.Frame(self.window, width=1, bg='lightgray')
        line.pack(side='left', fill='y', padx=10)


    def create_main(self, ):
        main = tk.Frame(self.window)
        main.pack(side='left', fill='both', expand=True)
        main_header = tk.Frame(main)
        main_header.pack(fill='x')
        search = tk.Entry(main_header)
        search.pack(side='left', fill='x', expand=True )

        search_button = tk.Button(main_header, text='Search', cursor="hand2")
        search_button.pack(side='right')



    def start(self):
        self.create_header()
        self.create_sidebar()
        self.create_main()
        self.window.mainloop()


app = WeatherApp()

app.start()