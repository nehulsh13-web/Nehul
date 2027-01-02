import tkinter as tk

def check_strength():
    password = password_entry.get()
    length = len(password)
    
    if length <= 5:
        result_label.config(text="Weak", fg="red")
    elif 6 <= length <= 8:
        result_label.config(text="Medium", fg="yellow")
    elif 8 < length <= 12:
        result_label.config(text="Strong", fg="light green")
    else:
        result_label.config(text="Very Strong", fg="dark green")

root = tk.Tk()
root.geometry("400x400")
root.title("Length Converter App")
root.configure(bg="slate gray")

title_label = tk.Label(
    root, 
    text="Password Strength Checker", 
    font=("Arial", 16, "bold"), 
    bg="slate gray", 
    fg="white"
)
title_label.pack(pady=20)

prompt_label = tk.Label(
    root, 
    text="Enter Password:", 
    font=("Arial", 12), 
    bg="slate gray", 
    fg="white"
)
prompt_label.pack(pady=5)

password_entry = tk.Entry(root, font=("Arial", 12), width=25, show="*")
password_entry.pack(pady=10)

check_button = tk.Button(
    root, 
    text="Check Strength", 
    font=("Arial", 12, "bold"), 
    bg="steel blue", 
    fg="white", 
    command=check_strength
)
check_button.pack(pady=15)

result_label = tk.Label(
    root, 
    text="", 
    font=("Arial", 14, "bold"), 
    bg="slate gray"
)
result_label.pack(pady=20)

root.mainloop()
