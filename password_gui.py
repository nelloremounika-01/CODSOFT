from tkinter import *
from tkinter import messagebox
import random
import string

root = Tk()
root.title("Password Generator")
root.geometry("500x550")
root.configure(bg="#1E1E2E")
root.resizable(False, False)

password_var = StringVar()
show_password = BooleanVar()

# Generate Password
def generate_password():
    try:
        length = int(length_entry.get())

        chars = ""

        if upper_var.get():
            chars += string.ascii_uppercase

        if lower_var.get():
            chars += string.ascii_lowercase

        if number_var.get():
            chars += string.digits

        if symbol_var.get():
            chars += string.punctuation

        if chars == "":
            messagebox.showerror(
                "Error",
                "Select at least one option!"
            )
            return

        password = "".join(
            random.choice(chars)
            for _ in range(length)
        )

        password_var.set(password)

        # Strength Check
        if length < 8:
            strength_label.config(
                text="🔴 Weak"
            )
        elif length < 12:
            strength_label.config(
                text="🟡 Medium"
            )
        else:
            strength_label.config(
                text="🟢 Strong"
            )

    except:
        messagebox.showerror(
            "Error",
            "Enter valid length"
        )

# Copy Password
def copy_password():
    root.clipboard_clear()
    root.clipboard_append(
        password_var.get()
    )

    messagebox.showinfo(
        "Copied",
        "Password Copied!"
    )

# Show / Hide Password
def toggle_password():
    if show_password.get():
        password_entry.config(show="")
    else:
        password_entry.config(show="*")

# Title
Label(
    root,
    text="🔐 PASSWORD GENERATOR",
    font=("Arial",18,"bold"),
    bg="#1E1E2E",
    fg="white"
).pack(pady=15)

# Length
Label(
    root,
    text="Password Length",
    bg="#1E1E2E",
    fg="white",
    font=("Arial",12)
).pack()

length_entry = Entry(
    root,
    font=("Arial",14),
    justify="center"
)

length_entry.pack(pady=10)

# Checkboxes
upper_var = IntVar(value=1)
lower_var = IntVar(value=1)
number_var = IntVar(value=1)
symbol_var = IntVar(value=1)

Checkbutton(
    root,
    text="Uppercase (A-Z)",
    variable=upper_var,
    bg="#1E1E2E",
    fg="white",
    selectcolor="#1E1E2E"
).pack()

Checkbutton(
    root,
    text="Lowercase (a-z)",
    variable=lower_var,
    bg="#1E1E2E",
    fg="white",
    selectcolor="#1E1E2E"
).pack()

Checkbutton(
    root,
    text="Numbers (0-9)",
    variable=number_var,
    bg="#1E1E2E",
    fg="white",
    selectcolor="#1E1E2E"
).pack()

Checkbutton(
    root,
    text="Symbols (!@#)",
    variable=symbol_var,
    bg="#1E1E2E",
    fg="white",
    selectcolor="#1E1E2E"
).pack()

# Generate Button
Button(
    root,
    text="⚡ Generate Password",
    font=("Arial",12,"bold"),
    bg="#4CAF50",
    fg="white",
    command=generate_password
).pack(pady=15)

# Password Box
password_entry = Entry(
    root,
    textvariable=password_var,
    font=("Arial",14),
    justify="center",
    width=28,
    show="*"
)

password_entry.pack(pady=10)

# Show Password
Checkbutton(
    root,
    text="👁 Show Password",
    variable=show_password,
    command=toggle_password,
    bg="#1E1E2E",
    fg="white",
    selectcolor="#1E1E2E"
).pack()

# Strength Label
strength_label = Label(
    root,
    text="",
    font=("Arial",12,"bold"),
    bg="#1E1E2E",
    fg="white"
)

strength_label.pack(pady=10)

# Copy Button
Button(
    root,
    text="📋 Copy Password",
    font=("Arial",12,"bold"),
    bg="#2196F3",
    fg="white",
    command=copy_password
).pack(pady=10)

# Footer
Label(
    root,
    text="CodSoft Python Internship - Task 3",
    bg="#1E1E2E",
    fg="white"
).pack(side="bottom", pady=15)

root.mainloop()