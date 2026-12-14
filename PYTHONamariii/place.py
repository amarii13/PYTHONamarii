from tkinter import *
from PIL import ImageTk,Image

root = Tk()
root.geometry('800x600')

Label(root, text="Trees", fg="black",font=("Courier", 15)).place(x=170, y=20)
Label(root, text="Ocean", fg="black",font=("Courier", 15)).place(x=570, y=20)
Label(root, text="Mountains", fg="black",font=("Courier", 15)).place(x=170, y=310)
Label(root, text="Sky", fg="black",font=("Courier", 15)).place(x=570, y=310)

imgl = (Image.open("ocean.jpg"))
resized_image1 = img1.resize((300, 200), Image.Resampling.LANCZOS)
new_image1 = ImageTk.Photoimage(resized_image1)

canvas = Canves(root, width = 325, height = 225)
canvas.create_image(15, 15, anchor=NW, image=new_image1)
canvas.place(x=50, y=50)


img2 = (Image.open("ocean.jpg"))
resized_image1 = img2.resize((300, 200), Image.Resampling.LANCZOS)
new_image2 = ImageTk.Photoimage(resized_image1)

canvas = Canves(root, width = 325, height = 225)
canvas.create_image(15, 15, anchor=NW, image=new_image2)
canvas.place(x=430, y=50)


img3 = (Image.open("ocean.jpg"))
resized_image1 = img3.resize((300, 200), Image.Resampling.LANCZOS)
new_image3= ImageTk.Photoimage(resized_image3)

canvas = Canves(root, width = 325, height = 225)
canvas.create_image(15, 15, anchor=NW, image=new_image3)
canvas.place(x=50, y=340)



img4 = (Image.open("ocean.jpg"))
resized_image1 = img4.resize((300, 200), Image.Resampling.LANCZOS)
new_image4= ImageTk.Photoimage(resized_image4)

canvas = Canves(root, width = 325, height = 225)
canvas.create_image(15, 15, anchor=NW, image=new_image3)
canvas.place(x=430, y=340)


root.mainloop()
