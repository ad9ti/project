#4.	Create a GUI based task manager where users can add, edit and remove tasks. Use Tkinter (buttons, listbox), SQLite/MySQL (task storage).
import tkinter as tk
import sqlite3
def add_task():
    task = entry.get()
    
    conn = sqlite3.connect("tasks.db")
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS tasks(task TEXT)")
    cur.execute("INSERT INTO tasks VALUES (?)", (task,))
    conn.commit()
    conn.close()
    
    listbox.insert(tk.END, task)

def delete_task():
    selected = listbox.curselection()
    if selected:
        listbox.delete(selected)

root = tk.Tk()
root.title("Task Manager")

entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Add Task", command=add_task).pack()
tk.Button(root, text="Delete Task", command=delete_task).pack()

listbox = tk.Listbox(root)
listbox.pack()

root.mainloop()