# Hello
from tkinter import *
from tkinter import ttk
from tkinter import messagebox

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

    namel.config(text = f" {name1} ")
    genl.config(text = f" {gender} ")
    counl.config(text = f" {country} ")
    agel.config(text = f" {age} ")
    addl.config(text = f" {address} ")

def AFAR():
    global name1,gender,country,age,address

    name1 = en1.get().strip()
    gender = var.get().strip()
    country = cb.get().strip()
    age = sp.get().strip()
    address = en2.get("1.0", END).strip()

    if not name1 or not gender or not country or not age or not address:
        messagebox.showerror("Error", "All fields are mandatory, please enter correctly!")
    else:
        messagebox.showinfo("Success", "Form submitted, we will get back to you shortly.")
        reviewinfo()
        en1.delete(0,END)
        en2.delete("1.0",END)
        var.set("")
        cb.set("Select Country")
        var3m.set(" ")
        var3o.set(" ")
        var3c.set(" ")
        var3C.set(" ")

        var4.set("18")       






lb1 = Label(win, text = "Job Application", bg = "#e8def8", font = ("Arial", 17, "bold"))
lb1.pack()
lb2 = Label(win, text= "All fields are mandatory.", bg = "#e8def8",font = ("calibri", 11, "italic"))
lb2.pack()



lb3 = Label(win, text = "Name:", bg = "#e8def8", font = ("Calibri", 10))
lb3.pack()
en1 = Entry(win)
en1.pack()

namel = Label(win, text = " ", bg = "#e8def8")
namel.pack(pady = 10)




lb4 = Label(win, text = "Gender:", bg = "#e8def8", font = ("Calibri", 10))
lb4.pack()
glist = (("Male"), ("Female"), ("Other"))
var = StringVar()
for i in glist:
    radio = Radiobutton(win, text=i, value=i,variable = var)
    radio.deselect()
    radio.pack()
    radio.deselect()

genl = Label(win, text = " ", bg = "#e8def8")
genl.pack(pady = 10)


lb5 = Label(win, text = "Country:", bg = "#e8def8", font = ("Calibri", 10))
lb5.pack()
clist = ["India", "USA", "Russia", "Japan", "UK"]
var2 = StringVar()
cb = ttk.Combobox(win, values= clist, textvariable=var2)
cb.set("Select Country")
cb.pack()

counl = Label(win, text = " ", bg = "#e8def8")
counl.pack(pady = 10)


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



lb6 = Label(win, text = "Age:", bg = "#e8def8", font = ("Calibri", 10))
lb6.pack()
var4 = IntVar()
sp = Spinbox(win, from_=18, to=122, wrap=True, textvariable = var4)
sp.pack()

agel = Label(win, text = " ", bg = "#e8def8")
agel.pack(pady = 10)



lb7 = Label(win, text = "Address:", bg = "#e8def8", font = ("Calibri", 10))
lb7.pack()
en2 = Text(win, bd = 3, bg = "#d0e7f9", height = 2, width = 40)
en2.pack()

addl = Label(win, text = " ", bg = "#e8def8")
addl.pack(pady = 10)


b = Button(win, text = "Submit", font = ("Arial", 12, "bold"), bg = "#dff5d8", command = AFAR)
b.pack()



win.mainloop()
