from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk

class App(Frame):
    def init(self, master):
        Frame.init(self, master)
        self.grid()
        self.create_widgets()

    def create_widgets(self):
        self.instruction = Label(self, text="Select an image to convert to grayscale", font=("Arial", 16))
        self.instruction.grid(row=0, column=0, columnspan=2, sticky=W)

        self.convert_button = Button(self, text="Convert", command=self.convert, font=("Arial", 16))
        self.convert_button.grid(row=1, column=0, sticky=W)

        self.quit_button = Button(self, text="Quit", command=self.quit, font=("Arial", 16))
        self.quit_button.grid(row=1, column=1, sticky=E)

        self.kreggscode_label = Label(self, text="BY KREGGSCODE", font=("Arial", 12), fg="red")
        self.kreggscode_label.grid(row=2, column=0, columnspan=2, sticky=S)

    def convert(self):
        file_path = filedialog.askopenfilename(filetypes=(("JPEG files", "*.jpg"), ("PNG files", "*.png")))
        if file_path:
            image = Image.open(file_path)
            image = image.convert('L')
            photo = ImageTk.PhotoImage(image)
            label = Label(image=photo)
            label.image = photo
            label.grid(row=3, column=0, columnspan=2, sticky=W+E+N+S)
            save_path = file_path.rsplit('.', 1)[0] + '_gray.png' # save the image in the same location with '_gray.png' suffix
            image.save(save_path)

            # open the converted image in a new dialog box with 500x500 size box
            top = Toplevel()
            top.title("Converted Image")
            img = Image.open(save_path)
            photo = ImageTk.PhotoImage(img)
            label = Label(top, image=photo)
            label.image = photo
            top.geometry(f"{img.size[0]}x{img.size[1]}") # use the original size of the image
            top.resizable(False, False)
            label.pack()

root = Tk()
("Grayscale")
root.geometry("500x400") # set a larger size for the window
app = App(root)
root.mainloop()