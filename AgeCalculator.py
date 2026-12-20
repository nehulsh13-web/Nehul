from tkinter import *
from datetime import date

root = Tk()
root.title("Age Calculator App")
root.geometry("400x400")
root.configure(bg="#e8f4f8")

def calculate_age():
    name = name_entry.get()
    birth_day = int(date_entry.get())
    birth_month = int(month_entry.get())
    birth_year = int(year_entry.get())
    
    today = date.today()
    age = today.year - birth_year - ((today.month, today.day) < (birth_month, birth_day))
    
    result_label.config(text=f"Hello {name}! You are {age} years old.")

frame = Frame(root, bg="#e8f4f8")
frame.pack(pady=30)

Label(frame, text="Name:", bg="#e8f4f8", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=10, sticky="w")
name_entry = Entry(frame, font=("Arial", 12))
name_entry.grid(row=0, column=1, padx=10, pady=10)

Label(frame, text="Date:", bg="#e8f4f8", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=10, sticky="w")
date_entry = Entry(frame, font=("Arial", 12))
date_entry.grid(row=1, column=1, padx=10, pady=10)

Label(frame, text="Month:", bg="#e8f4f8", font=("Arial", 12)).grid(row=2, column=0, padx=10, pady=10, sticky="w")
month_entry = Entry(frame, font=("Arial", 12))
month_entry.grid(row=2, column=1, padx=10, pady=10)

Label(frame, text="Year:", bg="#e8f4f8", font=("Arial", 12)).grid(row=3, column=0, padx=10, pady=10, sticky="w")
year_entry = Entry(frame, font=("Arial", 12))
year_entry.grid(row=3, column=1, padx=10, pady=10)

calc_button = Button(root, text="Calculate Age", command=calculate_age, bg="#4a90e2", fg="white", font=("Arial", 12, "bold"))
calc_button.pack(pady=10)

result_label = Label(root, text="", bg="#e8f4f8", fg="#1a365d", font=("Arial", 12, "bold"))
result_label.pack(pady=20)

root.mainloop()
