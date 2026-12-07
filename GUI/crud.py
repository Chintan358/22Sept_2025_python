
import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector as sql


# =====================================
# DATABASE CONNECTION
# =====================================

con = sql.connect(
    host="localhost",
    port=3306,
    user="root",
    password="root",
    database="python_gui"
)

cursor = con.cursor()


# =====================================
# FUNCTIONS
# =====================================

def clear_fields():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)


def load_data():
    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT * FROM user")
    records = cursor.fetchall()

    for record in records:
        tree.insert("", tk.END, values=record)


# CREATE
def insert_user():
    name = name_entry.get()
    email = email_entry.get()

    if name == "" or email == "":
        messagebox.showwarning("Warning", "Please enter all fields")
        return

    query = "INSERT INTO user (name, email) VALUES (%s, %s)"
    cursor.execute(query, (name, email))
    con.commit()

    messagebox.showinfo("Success", "User added successfully")

    clear_fields()
    load_data()


# SELECT DATA INTO INPUT FIELDS
def select_user(event):
    selected = tree.focus()

    if selected:
        values = tree.item(selected, "values")

        clear_fields()

        name_entry.insert(0, values[1])
        email_entry.insert(0, values[2])


# UPDATE
def update_user():
    selected = tree.focus()

    if not selected:
        messagebox.showwarning("Warning", "Please select a user")
        return

    values = tree.item(selected, "values")
    user_id = values[0]

    name = name_entry.get()
    email = email_entry.get()

    if name == "" or email == "":
        messagebox.showwarning("Warning", "Please enter all fields")
        return

    query = """
        UPDATE user
        SET name = %s, email = %s
        WHERE id = %s
    """

    cursor.execute(query, (name, email, user_id))
    con.commit()

    messagebox.showinfo("Success", "User updated successfully")

    clear_fields()
    load_data()


# DELETE
def delete_user():
    selected = tree.focus()

    if not selected:
        messagebox.showwarning("Warning", "Please select a user")
        return

    values = tree.item(selected, "values")
    user_id = values[0]

    confirm = messagebox.askyesno(
        "Confirm",
        "Are you sure you want to delete this user?"
    )

    if confirm:
        cursor.execute(
            "DELETE FROM user WHERE id = %s",
            (user_id,)
        )
        con.commit()

        messagebox.showinfo("Success", "User deleted successfully")

        clear_fields()
        load_data()


# =====================================
# TKINTER WINDOW
# =====================================

root = tk.Tk()
root.title("User Management System")
root.geometry("700x550")
root.config(bg="#f2f2f2")


# TITLE
title = tk.Label(
    root,
    text="USER MANAGEMENT SYSTEM",
    font=("Arial", 20, "bold"),
    bg="#f2f2f2",
    fg="#333333"
)
title.pack(pady=20)


# =====================================
# INPUT FRAME
# =====================================

input_frame = tk.Frame(root, bg="#f2f2f2")
input_frame.pack(pady=10)

# NAME
tk.Label(
    input_frame,
    text="Name:",
    font=("Arial", 12),
    bg="#f2f2f2"
).grid(row=0, column=0, padx=10, pady=10)

name_entry = tk.Entry(input_frame, font=("Arial", 12), width=30)
name_entry.grid(row=0, column=1, padx=10)


# EMAIL
tk.Label(
    input_frame,
    text="Email:",
    font=("Arial", 12),
    bg="#f2f2f2"
).grid(row=1, column=0, padx=10, pady=10)

email_entry = tk.Entry(input_frame, font=("Arial", 12), width=30)
email_entry.grid(row=1, column=1, padx=10)


# =====================================
# BUTTON FRAME
# =====================================

button_frame = tk.Frame(root, bg="#f2f2f2")
button_frame.pack(pady=15)

tk.Button(
    button_frame,
    text="Insert",
    width=12,
    bg="#28a745",
    fg="white",
    command=insert_user
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="Update",
    width=12,
    bg="#007bff",
    fg="white",
    command=update_user
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="Delete",
    width=12,
    bg="#dc3545",
    fg="white",
    command=delete_user
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame,
    text="Clear",
    width=12,
    bg="#6c757d",
    fg="white",
    command=clear_fields
).grid(row=0, column=3, padx=5)


# =====================================
# DATA TABLE
# =====================================

table_frame = tk.Frame(root)
table_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)

columns = ("id", "name", "email")

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=10
)

tree.heading("id", text="ID")
tree.heading("name", text="Name")
tree.heading("email", text="Email")

tree.column("id", width=70, anchor=tk.CENTER)
tree.column("name", width=200)
tree.column("email", width=300)

tree.pack(fill=tk.BOTH, expand=True)

# Select event
tree.bind("<<TreeviewSelect>>", select_user)


# LOAD DATA WHEN APPLICATION STARTS
load_data()


# =====================================
# RUN APPLICATION
# =====================================

root.mainloop()


# CLOSE DATABASE CONNECTION
cursor.close()
con.close()
