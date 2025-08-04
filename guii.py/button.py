'''from tkinter import *
root=Tk()
root.geometry("500x500")
a=Button(root,text="mikasa")
a.grid(row=0,column=1)
b=Button(root,text="arul")
b.grid(row=1,column=2) 
c=Button(root,text="goku")
c.place(x=100,y=100)
root.mainloop()
from tkinter import *
root = Tk()
root.geometry("1000x1000")
root.title("arul")
a=Entry(root)
a.grid(row=1,column=2)
root.mainloop()
from tkinter import *
r= Tk()
r.geometry("1000x1000")
r.title("DEMON SLAYER")
a=Frame(r,width="500",height="500",background="black")
c=Button(a,text="mikasa",background="pink",foreground="brown")
b=Entry(a)
b.place(x=180,y=200)
a.place(x=260,y=100)
c.place(x=220,y=220)
r.mainloop()





from tkinter import *

root=Tk()
root.geometry("500x500")
root.title("button")

e1=Entry(root)
e1.pack()

e2=Entry(root)
e2.pack()

e3=Entry(root)
e3.pack()

def a():
    a=int(e1.get())+int(e2.get())
    e3.delete(0,a)
    e3.insert(0,a)

b=Button(root,text="Submit",command=a)
b.pack()

root.mainloop()
from tkinter import *
root = Tk()
root.geometry("1000x1000")
root.title("arul")
g=Label(root,text="first name")
g.pack()
a=Entry(root)
a.pack()
h=Label(root,text="second name")
h.pack()
b=Entry(root)
b.pack()
j=Label(root,text="finaly")
j.pack()
c=Entry(root)
c.pack()
def s():
    a1=str(a.get())
    b1=str(b.get())
    c.insert(0,a1+b1)
z=Button(root,text="sumbit",command=s)
z.pack()
root.mainloop()'''
# gui.radiobutton
'''from tkinter import *
from tkinter import messagebox
root = Tk()
root.geometry("100x100")
root.title("radiobutton")
var=IntVar()
r1=Checkbutton(root,variable=var,text="python")
r1.pack()
var1=IntVar()
r2=Checkbutton(root,variable=var1,text="java")
r2.pack()
def s():
    a=var.get()
    b=var1.get()
    print(a,b)



z=Button(root,text="sumbit",command=s)
z.pack()
root.mainloop()

#checkbutton
from tkinter import *
r=Tk()
r.geometry("1000x1000")
r.title("register form")
k=Frame(r,width="10000",height="10000",background="dark green")
k.place(x=400,y=200)
a=Label(k,foreground="brown",text="Name:")
a.grid(row=0,column=0)
b=Label(k,foreground="cyan",text="Mail:")
b.grid(row=1,column=0)
c=Entry(k)
c.grid(row=0,column=1)
d=Entry(k)
d.grid(row=1,column=1)
e=Label(k,foreground="green",text="gender:")
e.grid(row=2,column=0)
var=IntVar()
r1=Radiobutton(k,foreground="red",variable=var,value=1,text="male")
r1.grid(row=3,column=1)
r2=Radiobutton(k,foreground="yellow",variable=var,value=2,text="female")
r2.grid(row=4,column=1)
f=Label(k,foreground="dark red",text="course:")
f.grid(row=5,column=0)
var1=IntVar()
r3=Checkbutton(k,foreground="red",variable=var1,text="python")
r3.grid(row=7,column=1)
var2=IntVar()
r4=Checkbutton(k,foreground="yellow",variable=var2,text="java")
r4.grid(row=8,column=1)
var3=IntVar()
r5=Checkbutton(k,variable=var3,text="c++")
r5.grid(row=9,column=1)
def s():
    a=c.get()
    b=d.get()
    print("name:",a)
    print("mail:",b)
    if var.get()==1:
        print("gender:male")
    elif var.get()==2:
        print("gender:female")
    g=var1.get()
    h=var2.get()
    i=var3.get()
    print(g,h,i)
s=Button(k,text="sumbit",command=s)
s.grid(row=10,column=1)

r.mainloop()


#combobox

from tkinter import *
from tkinter import ttk

root=Tk()
root.title("ComboBox")
root.geometry("500x400")


h=Frame(root,width="100",height="100",background="black")
h.place(relx=0.5,rely=0.4,anchor="center")
#create the label
l=Label(h,text="Select option",foreground="brown",background="cyan")
l.pack(padx=10,pady=10)

#create the combobox
options=["select","option1","option2","option3"]
a=ttk.Combobox(h,values=options,foreground="purple",background="cyan")
a.pack(padx=10,pady=10)

#set default value
a.set(options[0])
def submit():
    print("Selected option is:",a.get())

b=Button(h,text="Submit",command=submit,foreground="red",background="black")
b.pack(padx=75,pady=75)

root.mainloop()'''

#gui image

from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk

root=Tk()
root.title("Image")
root.geometry("500x400")


bg_image = Image.open("image.png")
bg_photo = ImageTk.PhotoImage(bg_image.resize((500,400)))

bg_label = Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)


form_frame = Frame(root, bg='gray', padx=10, pady=10)
form_frame.place(relx=0.5, rely=0.5, anchor='center')


a=Label(form_frame,text="NAME:", bg='gray',fg="white")
a.grid(row=0,column=0)
b=Entry(form_frame)
b.grid(row=0,column=1)
c=Label(form_frame,text="AGE:", bg='gray',fg="white")
c.grid(row=1,column=0)
d=Entry(form_frame)
d.grid(row=1,column=1)
e=Label(form_frame,text="PLACE:", bg='gray',fg="white")
e.grid(row=2,column=0)
f=Entry(form_frame)
f.grid(row=2,column=1)

def submit():
    
    print(b.get())
    print(d.get())
    print(f.get())
    messagebox.showerror("succseful","login")
b1=Button(form_frame,text="submit",command=submit,bg="blue",fg="white")
b1.grid(row=3,column=1)


root.mainloop()