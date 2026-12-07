from tkinter import *
import mysql.connector as sql

con = sql.connect(
    host="localhost",
    port=3306,
    user="root",
    password="root",
    database="python_gui"
)
cursor = con.cursor()


root = Tk()
root.geometry("500x500")
root.title("My App")


def create():
    uname = e1.get()
    email = e2.get()
    
    qry = "insert into user values(%s,%s,%s)"
    val = (0,uname,email)
    cursor.execute(qry,val)
    con.commit()
    print("data inserted")

l1 = Label(root, text="Username")
l1.place(x=100,y=100)

l2 = Label(root, text="Email")
l2.place(x=100,y=150)

e1 = Entry(root)
e1.place(x=200,y=100)

e2 = Entry(root)
e2.place(x=200,y=150)

b = Button(root,text="submit",command=create)
b.place(x=200,y=200)
root.mainloop()

