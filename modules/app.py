import tkinter as tk



window = tk.Tk()
window.title("Weather Forecast")
window.geometry("1300x700")

header = tk.Frame(window)
header.pack(fill='x', padx='10', pady='10')

label = tk.Label(header,
                 text='Weather Forecast',
                 font=("Arial", 24))
label.pack(side='left')

units_frame = tk.Frame(header)
units_frame.pack(side='right')

units_label = tk.Label(units_frame, text='Units:', font=("Arial", 16))
units_label.pack(side='left')

unit = tk.StringVar(value='C')

celsius_radio_button = tk.Radiobutton(units_frame, variable=unit, value='C')
celsius_radio_button.pack(side='left')

celsius_label = tk.Label(units_frame,
                        text='°C',
                         font=("Arial", 24))
celsius_label.pack(side='left')

fahrenheit_radio_button = tk.Radiobutton(units_frame, variable=unit, value="F")
fahrenheit_radio_button.pack(side='left')


fahrenheit_label = tk.Label(units_frame,
                        text='°F',
                         font=("Arial", 24))
fahrenheit_label.pack(side='right')

window.mainloop()