from tkinter import *

def convert():
    inches = float(entry.get())
    cm = inches * 2.54
    result_label.config(text=f"{cm:.2f} cm")

window = Tk()
window.title("Length Converter App")
window.geometry("400x400")
window.configure(bg="lightblue")

title_label = Label(window, text="Inches to Centimeters", font=("Arial", 16, "bold"), bg="lightblue", fg="navy")
title_label.pack(pady=20)

prompt_label = Label(window, text="Enter length in inches:", font=("Arial", 12), bg="lightblue")
prompt_label.pack(pady=5)

entry = Entry(window, font=("Arial", 12), bg="white", fg="black")
entry.pack(pady=10)

convert_btn = Button(window, text="Convert", font=("Arial", 12, "bold"), bg="navy", fg="white", command=convert)
convert_btn.pack(pady=15)

result_label = Label(window, text="", font=("Arial", 14, "bold"), bg="lightblue", fg="darkgreen")
result_label.pack(pady=20)

window.mainloop()
