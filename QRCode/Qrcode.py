from tkinter import *
from PIL import Image, ImageTk
import pyqrcode
import png

root = Tk()
root.geometry("550x575")
root.title("QR Code Generator")
root.resizable(False, False)
root.config(bg="#374D42")   

#  FUNC... 
def generate_qr():
    website = entry1.get()

    if website == "":
        return 0

    filename = "my_qr"
    qr = pyqrcode.create(website)
    qr.png(filename + ".png", scale=8)


    new_img = Image.open("my_qr.png")
    new_img = new_img.resize((250, 250))
    new_img = ImageTk.PhotoImage(new_img)

    Image_Label.config(image=new_img)
    Image_Label.image = new_img

#UI
# FRAME 
Main_frame = LabelFrame(root, padx=100, pady=7, borderwidth=3, relief="raised", bg="#2A2A40")
Main_frame.grid(row=0, column=1, padx=55, pady=10)

# Title
Text_label = Label(Main_frame, text="QR Code Generator",
                   font=("Comic Sans MS", 14, "bold"),
                   bg="#00ADB5", fg="white")
Text_label.grid(row=0, column=0, padx=20, pady=10)

# Image
Display_Image = ImageTk.PhotoImage(Image.open("image/images.png"))
Image_Label = Label(Main_frame, image=Display_Image, bg="#2A2A40", width=250, height=250)
Image_Label.grid(row=1, column=0, pady=20)

# Output Label
qr_label = Label(root, bg="#1E1E2F")
qr_label.place(x=200, y=250)

# Entry
entry1 = Entry(root, justify=CENTER, font=("Arial", 12))
entry1.place(x=100, y=400, width=350, height=30)

# Generate Button
button = Button(root, text="Generate QR",
                command=generate_qr,
                bg="#00ADB5", fg="white",
                font=("Arial", 10, "bold"))
button.place(x=200, y=440, width=150)

root.mainloop()