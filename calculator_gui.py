from tkinter import *

root = Tk()
root.title("Smart Calculator")
root.geometry("450x600")
root.configure(bg="#1E1E2E")
root.resizable(False, False)

expression = ""

def press(value):
    global expression

    if value == "×":
        expression += "*"
    elif value == "÷":
        expression += "/"
    else:
        expression += str(value)

    equation.set(expression)

def equal():
    global expression
    try:
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except:
        equation.set("Error")
        expression = ""

def clear():
    global expression
    expression = ""
    equation.set("")

def backspace():
    global expression
    expression = expression[:-1]
    equation.set(expression)

equation = StringVar()

# Title
Label(
    root,
    text="🧮 SMART CALCULATOR",
    font=("Arial", 18, "bold"),
    bg="#1E1E2E",
    fg="white"
).pack(pady=10)

# Display
Entry(
    root,
    textvariable=equation,
    font=("Arial", 20),
    justify="right",
    bd=8,
    relief=RIDGE,
    bg="white"
).pack(fill="both", padx=10, pady=10)

frame = Frame(root, bg="#1E1E2E")
frame.pack()

buttons = [
    ["C", "⌫", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "00", "="]
]

for r, row in enumerate(buttons):
    for c, text in enumerate(row):

        if text == "=":
            btn = Button(
                frame,
                text=text,
                width=5,
                height=2,
                font=("Arial", 14, "bold"),
                bg="#4CAF50",
                fg="white",
                command=equal
            )

        elif text == "C":
            btn = Button(
                frame,
                text=text,
                width=5,
                height=2,
                font=("Arial", 14, "bold"),
                bg="#F44336",
                fg="white",
                command=clear
            )

        elif text == "⌫":
            btn = Button(
                frame,
                text=text,
                width=5,
                height=2,
                font=("Arial", 14, "bold"),
                bg="#9C27B0",
                fg="white",
                command=backspace
            )

        elif text in ["+", "-", "×", "÷", "%"]:
            btn = Button(
                frame,
                text=text,
                width=5,
                height=2,
                font=("Arial", 14, "bold"),
                bg="#FF9800",
                fg="white",
                command=lambda t=text: press(t)
            )

        else:
            btn = Button(
                frame,
                text=text,
                width=5,
                height=2,
                font=("Arial", 14, "bold"),
                bg="#3949AB",
                fg="white",
                command=lambda t=text: press(t)
            )

        btn.grid(row=r, column=c, padx=5, pady=5)

Label(
    root,
    text="CodSoft Python Internship - Task 2",
    bg="#1E1E2E",
    fg="white",
    font=("Arial", 10)
).pack(side="bottom", pady=10)

root.mainloop()