import tkinter as tk
from tkinter import ttk,messagebox
from database import connect_db

def open_spacecraft():

    win=tk.Toplevel()
    win.title("Spacecraft Control")
    win.geometry("800x500")

    frame=tk.Frame(win)
    frame.pack(pady=10)

    labels=["ID","Name","Mission ID","Weight"]

    entries=[]

    for i,l in enumerate(labels):
        tk.Label(frame,text=l).grid(row=i,column=0)
        e=tk.Entry(frame)
        e.grid(row=i,column=1)
        entries.append(e)

    id_e,name_e,mis_e,w_e=entries

    table=ttk.Treeview(win,
        columns=("id","name","mission","weight"),
        show="headings")

    table.heading("id",text="ID")
    table.heading("name",text="Name")
    table.heading("mission",text="Mission")
    table.heading("weight",text="Weight")

    table.pack(fill="both",expand=True)

    def load():
        for r in table.get_children():
            table.delete(r)

        conn=connect_db()
        cur=conn.cursor()

        cur.execute("SELECT * FROM Spacecraft")

        for row in cur.fetchall():
            table.insert("",tk.END,values=row)

    def insert():

        conn=connect_db()
        cur=conn.cursor()

        cur.execute(
        "INSERT INTO Spacecraft VALUES(%s,%s,%s,%s)",
        (id_e.get(),name_e.get(),mis_e.get(),w_e.get())
        )

        conn.commit()
        load()

    def delete():

        selected=table.focus()

        if not selected:
            messagebox.showwarning("Select row")
            return

        data=table.item(selected,"values")

        conn=connect_db()
        cur=conn.cursor()

        cur.execute(
        "DELETE FROM Spacecraft WHERE spacecraft_id=%s",
        (data[0],)
        )

        conn.commit()
        load()

    btn=tk.Frame(win)
    btn.pack()

    tk.Button(btn,text="Insert",command=insert).grid(row=0,column=0,padx=5)
    tk.Button(btn,text="Delete",command=delete).grid(row=0,column=1,padx=5)
    tk.Button(btn,text="Refresh",command=load).grid(row=0,column=2,padx=5)

    load()