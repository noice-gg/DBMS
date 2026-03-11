import tkinter as tk
from tkinter import ttk
from database import connect_db

def open_telemetry():

    win=tk.Toplevel()
    win.title("Telemetry Monitoring")
    win.geometry("900x500")

    table=ttk.Treeview(win,
        columns=("id","sensor","station","time","value"),
        show="headings")

    table.heading("id",text="Telemetry ID")
    table.heading("sensor",text="Sensor")
    table.heading("station",text="Station")
    table.heading("time",text="Reading Time")
    table.heading("value",text="Value")

    table.pack(fill="both",expand=True)

    conn=connect_db()
    cur=conn.cursor()

    cur.execute("SELECT * FROM Telemetry")

    for row in cur.fetchall():
        table.insert("",tk.END,values=row)