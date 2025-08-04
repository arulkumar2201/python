from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk

root=Tk()
root.title("Image")
root.geometry("500x400")


bg_image = Image.open("car2.png")
bg_photo = ImageTk.PhotoImage(bg_image.resize((500,400)))

bg_label = Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)


f = Frame(root, bg='gray', padx=20, pady=20)
f.place(relx=0.5, rely=0.5, anchor='center')


a=Label(f,text="NAME:", foreground='black')
a.grid(row=0,column=0)
b=Entry(f)
b.grid(row=0,column=1)
c=Label(f,text="AGE:", fg='black')
c.grid(row=1,column=0)
d=Entry(f)
d.grid(row=1,column=1)
e=Label(f,text="PLACE:", fg='black')
e.grid(row=2,column=0)
f=Entry(f)
f.grid(row=2,column=1)

def submit():
    
    print(b.get())
    print(d.get())
    print(f.get())
    messagebox.showinfo("succseful","login")
b1=Button(f,text="submit",command=submit,bg="blue",fg="white")
b1.grid(row=3,column=1)


root.mainloop()
