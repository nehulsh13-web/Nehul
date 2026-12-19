from tkinter import *

window = Tk()
window.title("Getting Started with Widgets")
window.geometry("400x300")

desc_label = Label(window, text="This app multiplies two numbers.", bg="lightblue", fg="black")
desc_label.pack(pady=5)

label1 = Label(window, text="Enter first number:")
label1.pack()
entry1 = Entry(window)
entry1.pack(pady=5)

label2 = Label(window, text="Enter second number:")
label2.pack()
entry2 = Entry(window)
entry2.pack(pady=5)

def multiply():
    num1 = float(entry1.get())
    num2 = float(entry2.get())
    product = num1 * num2
    result_box.delete("1.0", END)
    result_box.insert(END, str(product))

calc_button = Button(window, text="Calculate Product", command=multiply, bg="lightgreen")
calc_button.pack(pady=10)

result_box = Text(window, height=2, width=25, bg="lightyellow")
result_box.pack(pady=5)

window.mainloop()
