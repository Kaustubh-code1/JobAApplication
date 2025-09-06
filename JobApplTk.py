# Hello
from tkinter import *
from tkinter import ttk

win = Tk()
win.geometry("650x750")
win.title("Job application")
win.config(bg = "#e8def8")



def reviewinfo():
    name = str(en1.get())
    gen = str(var.get())
    coun = str(cb.get())
    hob1 = str(var3m.get())
    hob2 = str(var3C.get())
    hob3 = str(var3c.get())
    hob4 = str(var3o.get())
    add = str(en2.get("1.0", "end"))

    lb8.config(text = f"Your name is {name}, you are a {gen}, you are from {coun}, your hobbies- {hob1}, {hob2}, {hob3}, and {hob4}. You live at {add}. Thank you for submitting, we will respond shortly.")




lb1 = Label(win, text = "Job Application", bg = "#e8def8", font = ("Arial", 17, "bold"))
lb1.pack()
lb2 = Label(win, text= "All fields are mandatory.", bg = "#e8def8",font = ("calibri", 11, "italic"))
lb2.pack()

fl4 = Label(win, text = " ", bg = "#e8def8")
fl4.pack()

lb3 = Label(win, text = "Name:", bg = "#e8def8", font = ("Calibri", 10))
lb3.pack()
en1 = Entry(win)
en1.pack()

fl3 = Label(win, text = " ", bg = "#e8def8")
fl3.pack()

lb4 = Label(win, text = "Gender:", bg = "#e8def8", font = ("Calibri", 10))
lb4.pack()
glist = (("Male"), ("Female"), ("Other"))
var = StringVar()
for i in glist:
    radio = Radiobutton(win, text=i, value=i,variable = var)
    radio.deselect()
    radio.pack()
    radio.deselect()

fl2 = Label(win, text = " ", bg = "#e8def8")
fl2.pack()

lb5 = Label(win, text = "Country:", bg = "#e8def8", font = ("Calibri", 10))
lb5.pack()
clist = ["India", "USA", "Russia", "Japan", "UK"]
var2 = StringVar()
cb = ttk.Combobox(win, values= clist, textvariable=var2)
cb.set("Select Country")
cb.pack()

fl1 = Label(win, text = " ", bg = "#e8def8")
fl1.pack()


lb6 = Label(win, text = "Hobbies:", bg = "#e8def8", font = ("Calibri", 10))
lb6.pack()

var3m = StringVar()
var3c = StringVar()
var3C = StringVar()
var3o = StringVar()
cb1 = Checkbutton(text="Music", onvalue = "Music", offvalue = " " ,variable = var3m)
cb1.deselect()
cb1.pack()
cb2 = Checkbutton(text="Coding", onvalue = "Coding", offvalue = " " ,variable = var3c)
cb2.deselect()
cb2.pack()
cb3 = Checkbutton(text="Composing", onvalue = "Composing", offvalue = " " ,variable = var3C)
cb3.deselect()
cb3.pack()
cb4 = Checkbutton(text="Others", onvalue = "Others", offvalue = " " ,variable = var3o)
cb4.deselect()
cb4.pack()


fl6 = Label(win, text = " ", bg = "#e8def8")
fl6.pack()

lb6 = Label(win, text = "Age:", bg = "#e8def8", font = ("Calibri", 10))
lb6.pack()
var4 = IntVar()
sp = Spinbox(win, from_=18, to=122, wrap=True, textvariable = var4)
sp.pack()

fl7 = Label(win, text = " ", bg = "#e8def8")
fl7.pack()

lb7 = Label(win, text = "Address:", bg = "#e8def8", font = ("Calibri", 10))
lb7.pack()
en2 = Text(win, bd = 3, bg = "#d0e7f9", height = 2, width = 40)
en2.pack()

fl8 = Label(win, text = " ", bg = "#e8def8")
fl8.pack()

b = Button(win, text = "Submit", font = ("Arial", 12, "bold"), bg = "#dff5d8", command = reviewinfo)
b.pack()

lb8 = Label(win, text = " ", bg = "#e8def8", font = ("Calibri", 10))
lb8.pack()

win.mainloop()