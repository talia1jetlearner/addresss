from tkinter import*
from tkinter.ttk import*
from tkinter.filedialog import*
from tkinter import messagebox
window = Tk()
window.title("Adress book")
window.geometry("700x400")

addresss= {}
def clear():
    name.delete(0,END)
    address.delete(0,END)
    mobile.delete(0,END)
    email.delete(0,END)
    birthday.delete(0,END)

def deleting():
    index= list.curselection()
    if index:
        del addresss[list.get(index)]
        list.delete(index)
        clear()
    else:
        messagebox.showinfo("Error","Please click on an item first!")

title= Label(window,text="My address book")
frame= Frame(window)
list= Listbox(frame,width=50)
edit= Button(window,text="Edit")
delete= Button(window,text="Delete",command= deleting)
save= Button(window, text="Save")
open= Button(window,text= "Open")
n= Label(window,text="Name:")
a= Label(window,text="Address:")
m= Label(window,text="Mobile:")
e= Label(window,text="Email:")
b= Label(window,text="Birthday:")
name= Entry(window)
address= Entry(window)
mobile= Entry(window)
email= Entry(window)
birthday= Entry(window)
add = Button(window,text="Add/Update")
cleared= Button(window,text="Clear",command= clear)

cleared.grid(row=0,column=0)
title.grid(row=0,column=1)
frame.grid(row=1,column=1)
list.grid(row=1,column=1)
edit.grid(row=5,column=0)
delete.grid(row=5,column=1)
save.grid(row=6, column=2)
open.grid(row=0,column=3)
n.grid(row=1,column=3)
a.grid(row=2,column=3)
m.grid(row=3,column=3)
e.grid(row=4,column=3)
b.grid(row=5,column=3)
name.grid(row=1,column=4)
address.grid(row=2,column=4)
mobile.grid(row=3,column=4)
email.grid(row=4,column=4)
birthday.grid(row=5,column=4)
add.grid(row=6,column=4)

window.mainloop()