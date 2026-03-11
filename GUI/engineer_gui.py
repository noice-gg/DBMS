import tkinter as tk
from tkinter import ttk
from database import connect_db

def open_engineer():

    win=tk.Toplevel()
    win.title("Engineer Management")
    win.geometry("700x500")

    table=ttk.Treeview(win,
        columns=("id","name","spec"),
        show="headings")

    table.heading("id",text="Engineer ID")
    table.heading("name",text="Name")
    table.heading("spec",text="Specialization")

    table.pack(fill="both",expand=True)

    conn=connect_db()
    cur=conn.cursor()

    cur.execute("SELECT * FROM Engineer")

    for row in cur.fetchall():
        table.insert("",tk.END,values=row)