import tkinter as tk

window = tk.Tk()
window.title("Weather Forecast")
window.geometry("1300x700")

header = tk.Frame(window)
header.pack(fill='x', padx='10')

label = tk.Label(header,
                 text='Weather Forecast',
                 font=("Arial", 24))
label.pack(side='left')

celsius_frame = tk.Frame(header)
celsius_frame.pack(side='right')



celsius_radio_button = tk.Radiobutton(celsius_frame)
celsius_radio_button.pack(side='left')
celsius_label = tk.Label(celsius_frame,
                        text='°C',
                         font=("Arial", 24))
celsius_label.pack(side='right')

# fahrenheit_radio_button = tk.Radiobutton(header)
# fahrenheit_radio_button.pack(side='right')



window.mainloop()