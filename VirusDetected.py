from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("200x200")

def msg():
    messagebox.showwarning("Alert", "Stop! Virus Found")
def msg1():
    messagebox.askquestion("Question Box","Do you want to continue?") 
button = Button(root, text="Scan for Virus", command=msg)
button.place(x=40, y=80)

button1 = Button(root, text = "Ask it", command=msg1)
button1.place(x=40, y=120)
root.mainloop()
