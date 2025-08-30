import tkinter as tk
from tkinter import messagebox
import random

def move_button(event):
    x = random.randint(0, shiv.winfo_width() - button_yes.winfo_width())
    y = random.randint(0, shiv.winfo_height() - button_yes.winfo_height())
    
    # Check if the new coordinates overlap with the button_no
    if x < button_no.winfo_x() + button_no.winfo_width() and x + button_yes.winfo_width() > button_no.winfo_x() and y < button_no.winfo_y() + button_no.winfo_height() and y + button_yes.winfo_height() > button_no.winfo_y():
        move_button(event)  # Retry with new coordinates
    else:
        button_yes.place(x=x, y=y)

def display_message():
    messagebox.showinfo("Message", "Idiot, I love you")

shiv = tk.Tk()
shiv.geometry("400x400")

label = tk.Label(shiv, text="Do you love me ?",font=("Helvetica", 20, "bold"), )
label.pack(pady=50)

button_yes = tk.Button(shiv, text="Yes", font=("Helvetica", 20, "bold"))
button_yes.bind("<Button-1>", move_button)
button_yes.pack()

button_no = tk.Button(shiv, text="Ok, I got it im ugly", font=("Helvetica", 17, "bold"), command=display_message)
button_no.pack(pady=50)
shiv.title("LOVE GAME BY Shiv")
shiv.mainloop()