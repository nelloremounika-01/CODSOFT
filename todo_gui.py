from tkinter import *
from tkinter import messagebox

# Functions
def add_task():
    task = task_entry.get()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task!")
    else:
        task_listbox.insert(END, "• " + task)
        task_entry.delete(0, END)

def delete_task():
    try:
        selected_task = task_listbox.curselection()[0]
        task_listbox.delete(selected_task)
    except:
        messagebox.showwarning("Warning", "Please select a task!")

def clear_tasks():
    confirm = messagebox.askyesno(
        "Clear Tasks",
        "Are you sure you want to clear all tasks?"
    )

    if confirm:
        task_listbox.delete(0, END)

# Main Window
root = Tk()
root.title("To-Do List Application")
root.geometry("600x650")
root.resizable(False, False)

root.configure(bg="#0A1931")
# Heading
title = Label(
    root,
    text="📝 TO-DO LIST",
    font=("Arial", 28, "bold"),
    bg="#0A1931",
    fg="white"
)
title.pack(pady=20)

subtitle = Label(
    root,
    text="Organize your tasks smartly 🚀",
    font=("Arial", 12),
    bg="#0A1931",
    fg="lightgray"
)
subtitle.pack()

# Task Entry Frame
entry_frame = Frame(root)
entry_frame.pack(pady=20)

task_entry = Entry(
    entry_frame,
    width=35,
    font=("Arial", 14),
    bd=3,
    relief="solid"
)
task_entry.grid(row=0, column=0, padx=10)

add_button = Button(
    entry_frame,
    text="➕ Add",
    width=12,
    font=("Arial", 11, "bold"),
    bg="#4FC3F7",
    fg="white",
    command=add_task
)
add_button.grid(row=0, column=1)

# Task List Frame
list_frame = Frame(root)
list_frame.pack(pady=20)

scrollbar = Scrollbar(list_frame)

task_listbox = Listbox(
    list_frame,
    width=50,
    height=18,
    font=("Arial", 12),
    bg="#16213E",
    fg="white",
    selectbackground="#4FC3F7",
    yscrollcommand=scrollbar.set
)


scrollbar.config(command=task_listbox.yview)
scrollbar.pack(side=RIGHT, fill=Y)
task_listbox.pack(side=LEFT)

# Sample Tasks
task_listbox.insert(END, "🌅 Wake up early")
task_listbox.insert(END, "📚 Study Python Basics")
task_listbox.insert(END, "💻 Complete CodSoft Task")
task_listbox.insert(END, "🚀 Upload Project to GitHub")
task_listbox.insert(END, "🎥 Record Demo Video")

# Button Frame
button_frame = Frame(root)
button_frame.pack(pady=20)

delete_button = Button(
    button_frame,
    text="🗑 Delete",
    width=15,
    font=("Arial", 10, "bold"),
    bg="#FF5252",
    fg="white",
    command=delete_task
)
delete_button.grid(row=0, column=0, padx=10)

clear_button = Button(
    button_frame,
    text="🧹 Clear",
    width=15,
    font=("Arial", 10, "bold"),
    bg="#FFB300",
    fg="white",
    command=clear_tasks
)
clear_button.grid(row=0, column=1, padx=10)

footer = Label(
    root,
    text="✨ CodSoft Python Internship Project ✨",
    font=("Arial", 10, "bold"),
    bg="#0A1931",
    fg="white"
)
footer.pack(pady=20)

root.mainloop()