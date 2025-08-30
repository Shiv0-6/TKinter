import tkinter as shiv

def love():
    label.config(text="I LOVE YOU ❤️")

def beauty():
    label.config(text="YOU ARE BEAUTIFUL")


root = shiv.Tk()
root.geometry("400x400")
root.title("Shiv APP")

button1 = shiv.Button(root, text="How you feel", command=love, bg="red", fg="white", font=("Arial", 16))
button1.pack(pady=10)

button2 = shiv.Button(root, text="What do you think about me?", command=beauty, bg="OLIVE", fg="white", font=("Arial", 16))
button2.pack(pady=10)

label = shiv.Label(root, text="", font=("Arial", 20), fg="red")
label.pack(pady=10)

root.mainloop()