import tkinter as tk
import qrcode

def generate_qr_code():
  # get the text input from the user
  text = text_entry.get()    
    
  # create a QR code instance  
  qr = qrcode.QRCode(version=1, box_size=10, border=5)  

    # add the data to the QR code instance
  qr.add_data(text)  

    # make the QR code image
  qr.make(fit=True  )

    # show the QR code image
  img = qr.make_image(fill_color="black", back_color="white")
  img.show()  

# create a Tkinter window
window = tk.Tk()
window.title("QR Code Generator BY SHIVAM")

# create a label for the text input
text_label = tk.Label(window, text="Enter text to generate QR code:")
text_label.pack()

# create a text entry field for the user input
text_entry = tk.Entry(window)
text_entry.pack()

# create a button to generate the QR code
button = tk.Button(window, text="Generate QR Code", command=generate_qr_code)
button.pack()

# set the size of the window
window.geometry("500x300")

# start the Tkinter event loop
window.mainloop()