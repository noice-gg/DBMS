import tkinter as tk
from tkinter import messagebox
from database import connect_db


def login():

    conn = connect_db()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM Users WHERE username=%s AND password=%s",
        (username.get(), password.get())
    )

    result = cur.fetchone()

    if result:

        root.destroy()   # close login window

        import gui       # import AFTER destroying login
        gui.start_app()  # open dashboard

    else:
        messagebox.showerror("Error","Invalid username or password")

def open_signup():

    signup = tk.Toplevel(root)
    signup.title("Sign Up")
    signup.geometry("300x220")

    tk.Label(signup,text="New Username").pack(pady=5)
    new_user = tk.Entry(signup)
    new_user.pack()

    tk.Label(signup,text="New Password").pack(pady=5)
    new_pass = tk.Entry(signup,show="*")
    new_pass.pack()

    def register():

        conn = connect_db()
        cur = conn.cursor()

        try:
            cur.execute(
                "INSERT INTO Users(username,password) VALUES(%s,%s)",
                (new_user.get(),new_pass.get())
            )

            conn.commit()

            messagebox.showinfo("Success","Account Created")
            signup.destroy()

        except:
            messagebox.showerror("Error","User already exists")

    tk.Button(signup,text="Register",command=register).pack(pady=10)


# LOGIN WINDOW

root = tk.Tk()
root.title("🚀 Space Mission Login")
root.geometry("320x220")

tk.Label(root,text="Username").pack(pady=5)
username = tk.Entry(root)
username.pack()

tk.Label(root,text="Password").pack(pady=5)
password = tk.Entry(root,show="*")
password.pack()

tk.Button(root,text="Login",width=15,command=login).pack(pady=10)

tk.Button(root,text="Sign Up",width=15,command=open_signup).pack()

root.mainloop()