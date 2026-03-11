import tkinter as tk
from tkinter import ttk,messagebox
from database import connect_db

def open_mission():

    win = tk.Toplevel()
    win.title("Mission Management")
    win.geometry("800x500")

    frame = tk.Frame(win)
    frame.pack(pady=10)

    labels = ["Mission ID","Mission Name","Mission Type","Status"]

    entries = []

    for i,label in enumerate(labels):
        tk.Label(frame,text=label).grid(row=i,column=0)
        e = tk.Entry(frame)
        e.grid(row=i,column=1)
        entries.append(e)

    id_e,name_e,type_e,status_e = entries

    table = ttk.Treeview(win,
        columns=("id","name","type","status"),
        show="headings")

    for c in ("id","name","type","status"):
        table.heading(c,text=c)

    table.pack(fill="both",expand=True)

    def load():
        for r in table.get_children():
            table.delete(r)

        conn = connect_db()
        cur = conn.cursor()

        cur.execute("SELECT * FROM Mission")

        for row in cur.fetchall():
            table.insert("",tk.END,values=row)

    def insert():

        conn = connect_db()
        cur = conn.cursor()

        cur.execute(
        "INSERT INTO Mission VALUES (%s,%s,%s,%s)",
        (
            id_e.get(),
            name_e.get(),
            type_e.get(),
            status_e.get()
        ))

        conn.commit()
        load()

    def delete():

        selected = table.focus()
        data = table.item(selected)["values"]

        conn = connect_db()
        cur = conn.cursor()

        cur.execute("DELETE FROM Mission WHERE mission_id=%s",(data[0],))
        conn.commit()

        load()

    def update():

        conn = connect_db()
        cur = conn.cursor()

        cur.execute("""
        UPDATE Mission
        SET mission_name=%s,
            mission_type=%s,
            status=%s
        WHERE mission_id=%s
        """,
        (
            name_e.get(),
            type_e.get(),
            status_e.get(),
            id_e.get()
        ))

        conn.commit()
        load()

    btn_frame = tk.Frame(win)
    btn_frame.pack()

    tk.Button(btn_frame,text="Insert",command=insert).grid(row=0,column=0,padx=5)
    tk.Button(btn_frame,text="Update",command=update).grid(row=0,column=1,padx=5)
    tk.Button(btn_frame,text="Delete",command=delete).grid(row=0,column=2,padx=5)
    tk.Button(btn_frame,text="Refresh",command=load).grid(row=0,column=3,padx=5)

    load()