#3.	Design a GUI for student registration for a course and store these details in a database. Use Tkinter for UI, SQLite/MySQL for database storage.
import tkinter as tk
import sqlite3

def register():
    name = name_entry.get()
    course = course_entry.get()
    
    conn = sqlite3.connect("students.db") 
    cur = conn.cursor()
    
    cur.execute("CREATE TABLE IF NOT EXISTS students(name TEXT, course TEXT)") 
    cur.execute("INSERT INTO students VALUES (?, ?)", (name, course))
    
    conn.commit() 
    conn.close() 

root = tk.Tk()
root.title("Student Registration")

tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Course").pack()
course_entry = tk.Entry(root)
course_entry.pack()

tk.Button(root, text="Register", command=register).pack()

root.mainloop()