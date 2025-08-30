from tkinter import *

class Painter:
  def __init__(self, master):
    self.master = master
    self.master.title("BASIC PAINTER BY KREGGSCODE")
    self.width = 800
    self.height = 500
    self.color = "black"
    self.line_width = 1
    self.create_widgets()
    self.create_canvas()

  def create_widgets(self):
    # Color and width selection
    Label(self.master, text="Color:").grid(row=0, column=0)
    self.color_menu = OptionMenu(self.master, StringVar(), "black", "red", "green", "blue", command=self.change_color)
    self.color_menu.grid(row=0, column=1)
    Label(self.master, text="Width:").grid(row=1, column=0)
    self.width_menu = OptionMenu(self.master, IntVar(), 1, 2, 3, 4, 5, command=self.change_width)
    self.width_menu.grid(row=1, column=1)

    # Clear and Quit buttons
    Button(self.master, text="Clear", command=self.clear_canvas).grid(row=0, column=2)
    Button(self.master, text="Quit", command=self.quit).grid(row=1, column=2)

  def create_canvas(self):
    self.canvas = Canvas(self.master, width=self.width, height=self.height, bg="white")
    self.canvas.grid(row=2, columnspan=3)
    self.canvas.bind("<B1-Motion>", self.draw)

  def draw(self, event):
    x1, y1 = (event.x - self.line_width), (event.y - self.line_width)
    x2, y2 = (event.x + self.line_width), (event.y + self.line_width)
    self.canvas.create_oval(x1, y1, x2, y2, fill=self.color, outline=self.color)

  def change_color(self, color):
    self.color = color

  def change_width(self, width):
    self.line_width = width

  def clear_canvas(self):
    self.canvas.delete("all")

  def quit(self):
    self.master.destroy()

if __name__ == "__main__":
    root = Tk()
    painter = Painter(root)
    root.mainloop()