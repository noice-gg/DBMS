import tkinter as tk
from tkinter import ttk
from database import connect_db

def open_reports():

    win=tk.Toplevel()
    win.title("Mission Reports")
    win.geometry("800x500")

    table=ttk.Treeview(win,
        columns=("mission","spacecraft"),
        show="headings")

    table.heading("mission",text="Mission")
    table.heading("spacecraft",text="Spacecraft")

    table.pack(fill="both",expand=True)

    conn=connect_db()
    cur=conn.cursor()

    cur.execute("""
        SELECT Mission.mission_name,
               Spacecraft.spacecraft_name
        FROM Mission
        JOIN Spacecraft
        ON Mission.mission_id=Spacecraft.mission_id
    """)

    for row in cur.fetchall():
        table.insert("",tk.END,values=row)