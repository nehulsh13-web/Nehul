import tkinter as tk

def calculate_interest():
    try:
        p = float(principal_entry.get())
        t = float(time_entry.get())
        r = float(rate_entry.get())

        simple_interest = (p * t * r) / 100
        compound_interest = p * ((1 + (r / 100)) ** t) - p

        si_result_label.config(text=f"Simple Interest: {simple_interest:.2f}", fg="navy")
        ci_result_label.config(text=f"Compound Interest: {compound_interest:.2f}", fg="dark green")
    except ValueError:
        si_result_label.config(text="Please enter valid numbers.", fg="red")
        ci_result_label.config(text="")

root = tk.Tk()
root.geometry("400x400")
root.title("Age Calculator App")
root.configure(bg="alice blue")

title_label = tk.Label(
    root,
    text="Interest Calculator",
    font=("Arial", 16, "bold"),
    bg="alice blue",
    fg="midnight blue"
)
title_label.pack(pady=15)

input_frame = tk.Frame(root, bg="alice blue")
input_frame.pack(pady=10)

principal_label = tk.Label(input_frame, text="Principal:", font=("Arial", 12), bg="alice blue", fg="black")
principal_label.grid(row=0, column=0, padx=10, pady=8, sticky="e")
principal_entry = tk.Entry(input_frame, font=("Arial", 12), width=18)
principal_entry.grid(row=0, column=1, padx=10, pady=8)

time_label = tk.Label(input_frame, text="Time (in years):", font=("Arial", 12), bg="alice blue", fg="black")
time_label.grid(row=1, column=0, padx=10, pady=8, sticky="e")
time_entry = tk.Entry(input_frame, font=("Arial", 12), width=18)
time_entry.grid(row=1, column=1, padx=10, pady=8)

rate_label = tk.Label(input_frame, text="Rate of Interest (%):", font=("Arial", 12), bg="alice blue", fg="black")
rate_label.grid(row=2, column=0, padx=10, pady=8, sticky="e")
rate_entry = tk.Entry(input_frame, font=("Arial", 12), width=18)
rate_entry.grid(row=2, column=1, padx=10, pady=8)

calc_button = tk.Button(
    root,
    text="Calculate",
    font=("Arial", 12, "bold"),
    bg="royal blue",
    fg="white",
    command=calculate_interest
)
calc_button.pack(pady=15)

si_result_label = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="alice blue")
si_result_label.pack(pady=5)

ci_result_label = tk.Label(root, text="", font=("Arial", 12, "bold"), bg="alice blue")
ci_result_label.pack(pady=5)

root.mainloop()
