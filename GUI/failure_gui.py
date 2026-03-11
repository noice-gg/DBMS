import tkinter as tk
from tkinter import ttk
from database import connect_db

def open_failure():

    win=tk.Toplevel()
    win.title("Failure Management")
    win.geometry("800x500")

    table=ttk.Treeview(win,
        columns=("id","anomaly","cause","impact","status"),
        show="headings")

    table.heading("id",text="Failure ID")
    table.heading("anomaly",text="Anomaly ID")
    table.heading("cause",text="Root Cause")
    table.heading("impact",text="Impact")
    table.heading("status",text="Status")

    table.pack(fill="both",expand=True)

    conn=connect_db()
    cur=conn.cursor()

    cur.execute("SELECT * FROM Failure")

    for row in cur.fetchall():
        table.insert("",tk.END,values=row)