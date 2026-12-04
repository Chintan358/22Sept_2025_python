from tkinter import *
import sqlite3 as sql

con = sql.connect("mydb.db")



root = Tk()
root.geometry("500x500")
root.title("App")

def create():
   id = e0.get()
   name =  e1.get()
   email = e2.get()
   phone = e3.get()
   qry = f"insert into reg values({id},'{name}','{email}','{phone}')" 
   con.execute(qry)
   con.commit()
   print("inserted")

l0 = Label(root, text="Id")
l0.place(x=100,y=50)

l1 = Label(root, text="Username")
l1.place(x=100,y=100)

l2 = Label(root, text="Email")
l2.place(x=100,y=150)

l3 = Label(root, text="Phone")
l3.place(x=100,y=200)

e0  =Entry(root)
e0.place(x=200,y=50)

e1  =Entry(root)
e1.place(x=200,y=100)

e2  =Entry(root)
e2.place(x=200,y=150)

e3  =Entry(root)
e3.place(x=200,y=200)

b  =Button(root,text="submit",command=create)
b.place(x=200,y=250,width=120)

root.mainloop()
