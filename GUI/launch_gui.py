import tkinter as tk
from tkinter import ttk,messagebox
from database import connect_db

def open_launch():

    win = tk.Toplevel()
    win.title("Launch Vehicle Management")
    win.geometry("800x500")

    frame = tk.Frame(win)
    frame.pack(pady=10)

    labels = ["Vehicle ID","Vehicle Name","Manufacturer","Thrust"]

    entries=[]

    for i,l in enumerate(labels):
        tk.Label(frame,text=l).grid(row=i,column=0)
        e=tk.Entry(frame)
        e.grid(row=i,column=1)
        entries.append(e)

    id_e,name_e,man_e,thr_e=entries

    table=ttk.Treeview(win,columns=("id","name","man","thr"),show="headings")

    table.heading("id",text="Vehicle ID")
    table.heading("name",text="Name")
    table.heading("man",text="Manufacturer")
    table.heading("thr",text="Thrust")

    table.pack(fill="both",expand=True)

    def load():
        for r in table.get_children():
            table.delete(r)

        conn=connect_db()
        cur=conn.cursor()

        cur.execute("SELECT * FROM LaunchVehicle")

        for row in cur.fetchall():
            table.insert("",tk.END,values=row)

    def insert():
        conn=connect_db()
        cur=conn.cursor()

        cur.execute(
            "INSERT INTO LaunchVehicle VALUES(%s,%s,%s,%s)",
            (id_e.get(),name_e.get(),man_e.get(),thr_e.get())
        )

        conn.commit()
        load()

    def delete():
        selected=table.focus()

        if not selected:
            messagebox.showwarning("Warning","Select a row")
            return

        data=table.item(selected,"values")

        conn=connect_db()
        cur=conn.cursor()

        cur.execute("DELETE FROM LaunchVehicle WHERE vehicle_id=%s",(data[0],))
        conn.commit()

        load()

    btn=tk.Frame(win)
    btn.pack()

    tk.Button(btn,text="Insert",command=insert).grid(row=0,column=0,padx=5)
    tk.Button(btn,text="Delete",command=delete).grid(row=0,column=1,padx=5)
    tk.Button(btn,text="Refresh",command=load).grid(row=0,column=2,padx=5)

    load()