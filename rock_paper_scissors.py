from tkinter import *
import random

root = Tk()
root.title("RPS PRO")
root.geometry("650x650")
root.configure(bg="#0F172A")
root.resizable(False, False)

choices = ["Rock", "Paper", "Scissors"]

user_score = 0
computer_score = 0
matches = 0

def play(user_choice):
    global user_score, computer_score, matches

    computer_choice = random.choice(choices)
    matches += 1

    user_choice_label.config(
        text=f"👤 You Chose: {user_choice}"
    )

    computer_choice_label.config(
        text=f"🤖 Computer Chose: {computer_choice}"
    )

    if user_choice == computer_choice:

        result_label.config(
            text="🤝 It's a Tie!",
            fg="yellow"
        )

    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):

        user_score += 1

        result_label.config(
            text="🏆 You Win!",
                    fg="lightgreen"
        )

    else:

        computer_score += 1

        result_label.config(
            text="❌ Computer Wins!",
            fg="red"
        )

    score_label.config(
        text=f"👤 You: {user_score}   |   🤖 Computer: {computer_score}"
    )

    match_label.config(
        text=f"🎯 Matches Played: {matches}"
    )

    if user_score >= 5:
        badge_label.config(
            text="🏆 Champion",
            fg="gold"
        )
    elif user_score >= 3:
        badge_label.config(
            text="🥈 Pro Player",
            fg="lightgreen"
        )
    else:
        badge_label.config(
            text="🥉 Beginner",
            fg="white"
        )

def reset_game():
    global user_score, computer_score, matches

    user_score = 0
    computer_score = 0
    matches = 0

    score_label.config(
        text="👤 You: 0   |   🤖 Computer: 0"
    )

    match_label.config(
        text="🎯 Matches Played: 0"
    )

    result_label.config(text="")
    user_choice_label.config(text="")
    computer_choice_label.config(text="")
    badge_label.config(text="🥉 Beginner")

# Title
Label(
    root,
    text="🎮 ROCK PAPER SCISSORS PRO",
    font=("Arial", 22, "bold"),
    bg="#0F172A",
    fg="#38BDF8"
).pack(pady=15)

badge_label = Label(
    root,
    text="🥉 Beginner",
    font=("Arial", 14, "bold"),
    bg="#0F172A",
    fg="white"
)
badge_label.pack()

score_label = Label(
    root,
    text="👤 You: 0   |   🤖 Computer: 0",
    font=("Arial", 15, "bold"),
    bg="#0F172A",
    fg="white"
)
score_label.pack(pady=10)

match_label = Label(
    root,
    text="🎯 Matches Played: 0",
    font=("Arial", 13),
    bg="#0F172A",
    fg="white"
)
match_label.pack()

button_frame = Frame(root, bg="#0F172A")
button_frame.pack(pady=25)

Button(
    button_frame,
    text="🪨 Rock",
    width=12,
    height=2,
    bg="#2563EB",
    fg="white",
    font=("Arial", 12, "bold"),
    command=lambda: play("Rock")
).grid(row=0, column=0, padx=10)

Button(
    button_frame,
    text="📄 Paper",
    width=12,
    height=2,
    bg="#16A34A",
    fg="white",
    font=("Arial", 12, "bold"),
    command=lambda: play("Paper")
).grid(row=0, column=1, padx=10)

Button(
    button_frame,
    text="✂️ Scissors",
    width=12,
    height=2,
    bg="#DC2626",
    fg="white",
    font=("Arial", 12, "bold"),
    command=lambda: play("Scissors")
).grid(row=0, column=2, padx=10)

user_choice_label = Label(
    root,
    text="",
    font=("Arial", 14),
    bg="#0F172A",
    fg="white"
)
user_choice_label.pack(pady=10)

computer_choice_label = Label(
    root,
    text="",
    font=("Arial", 14),
    bg="#0F172A",
    fg="white"
)
computer_choice_label.pack(pady=10)

result_label = Label(
    root,
    text="",
    font=("Arial", 20, "bold"),
    bg="#0F172A"
)
result_label.pack(pady=20)

Button(
    root,
    text="🔄 Reset Game",
    width=18,
    height=2,
    bg="#F59E0B",
    fg="white",
    font=("Arial", 12, "bold"),
    command=reset_game
).pack(pady=20)

Label(
    root,
    text="CodSoft Python Internship - Task 4",
    bg="#0F172A",
    fg="white",
    font=("Arial", 10)
).pack(side="bottom", pady=15)

root.mainloop()