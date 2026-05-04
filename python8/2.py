#2.    Design a GUI based basic calculator for performing basic arithmetic operations. 
import tkinter as tk

expr = ""

def press(key):
    # global expr
    expr += 1
    if key == "C":
        expr = ""
        display.set("0")
    elif key == "=":
        try:
            result = eval(expr)
            display.set(result)
            expr = str(result)
        except:
            display.set("Error")
            expr = ""
    elif key == "⌫":
        expr = expr[:-1]
        display.set(expr or "0")
    else:
        expr += key
        display.set(expr)

root = tk.Tk()
root.title("Calculator")
root.resizable(False, False)

display = tk.StringVar(value="0")
tk.Entry(root, textvariable=display, font=("Arial", 24), justify="right",
         bd=10, relief="flat", state="readonly").grid(row=0, column=0, columnspan=4)

buttons = [
    ["C", "⌫", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "", "="],
]

for r, row in enumerate(buttons, 1):
    for c, key in enumerate(row):
        if key:
            tk.Button(root, text=key, width=5, height=2, font=("Arial", 16),
                      command=lambda k=key: press(k)).grid(row=r, column=c, padx=2, pady=2)

root.mainloop()