#Design a login and signup authentication system.
import tkinter as tk
import sqlite3

def signup():
    user = username.get()
    pwd = password.get()
    
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS users(username TEXT, password TEXT)")
    cur.execute("INSERT INTO users VALUES (?, ?)", (user, pwd))
    conn.commit()
    conn.close()
    status.set("Signup Successful")

def login():
    user = username.get()
    pwd = password.get()
    
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username=? AND password=?", (user, pwd))
    result = cur.fetchone()
    conn.close()
    
    if result:
        status.set("Login Successful")
    else:
        status.set("Invalid Credentials")

root = tk.Tk()
root.title("Login System")

tk.Label(root, text="Username").pack()
username = tk.Entry(root)
username.pack()

tk.Label(root, text="Password").pack()
password = tk.Entry(root, show="*")
password.pack()

status = tk.StringVar()

tk.Button(root, text="Signup", command=signup).pack()
tk.Button(root, text="Login", command=login).pack()

tk.Label(root, textvariable=status).pack()

root.mainloop()