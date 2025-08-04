from tkinter import *
from PIL import Image, ImageTk
from tkinter import  messagebox
r=Tk()
r.geometry("500x400")
r.title("bank application")

bg_image=Image.open("tanjiro.jpg")
bg_photo=ImageTk.PhotoImage(bg_image.resize((1500,1000)))

bg_label=Label(r,image=bg_photo)
bg_label.place(x=0,y=0,relwidth=1,relheight=1)
f=Frame(r,bg="gray",width=250,height=250)
f.place(relx=0.5,rely=0.5,anchor="center")
f1=Frame(r,bg="black",width=200,height=200)
f1.place(relx=0.5,rely=0.5,anchor="center")
l=Label(f,text="[bank application]",foreground="purple",bg="light green")
l.place(x=80,y=5)

 
def login():
    g=Tk()
    g.geometry("400x200")
    g.title("bank")
    l1=Label(g,text="USER NAME :",bg="light blue",fg="black")
    l1.place(x=50,y=50)
    e=Entry(g)
    e.place(x=130,y=50)
    l1=Label(g,text="PASSWORD :",bg="light blue",fg="black")
    l1.place(x=50,y=80)
    e2=Entry(g)
    e2.place(x=130,y=80)
    def submit():
        user=e.get()
        password=e2.get()
        if user=="arul" and password=="mikasa":
            messagebox.showerror("succseful","login")
        else:
             messagebox.showerror("error","your login failed")
    b2=Button(g,text="login",command=submit) 
    b2.place(x=130,y=100)   
    
b1=Button(f1,text="admin",command=login,bg="light green",fg="purple")
b1.place(x=80,y=80)


    

r.mainloop()
