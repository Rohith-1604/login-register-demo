import tkinter as tk
from tkinter import messagebox
import random

class RockPaperScissors:
    def __init__(self, master):
        self.master = master
        self.master.title("Rock Paper Scissors")

        self.player_score = 0
        self.computer_score = 0

        self.frame_top = tk.Frame(self.master)
        self.frame_top.pack()

        self.label_title = tk.Label(self.frame_top, text="Rock Paper Scissors", font=("Helvetica", 18))
        self.label_title.pack(pady=10)

        self.frame_middle = tk.Frame(self.master)
        self.frame_middle.pack()

        self.label_instruction = tk.Label(self.frame_middle, text="Select an option:")
        self.label_instruction.pack()

        self.button_rock = tk.Button(self.frame_middle, text="Rock", command=lambda: self.play("Rock"))
        self.button_rock.pack(side=tk.LEFT, padx=10)

        self.button_paper = tk.Button(self.frame_middle, text="Paper", command=lambda: self.play("Paper"))
        self.button_paper.pack(side=tk.LEFT, padx=10)

        self.button_scissors = tk.Button(self.frame_middle, text="Scissors", command=lambda: self.play("Scissors"))
        self.button_scissors.pack(side=tk.LEFT, padx=10)

        self.frame_bottom = tk.Frame(self.master)
        self.frame_bottom.pack()

        self.label_score = tk.Label(self.frame_bottom, text="Player: 0 | Computer: 0")
        self.label_score.pack()

    def play(self, player_choice):
        choices = ["Rock", "Paper", "Scissors"]
        computer_choice = random.choice(choices)

        result = self.determine_winner(player_choice, computer_choice)
        if result == "Player":
            self.player_score += 1
        elif result == "Computer":
            self.computer_score += 1

        self.update_scoreboard()
        messagebox.showinfo("Result", f"Player choice: {player_choice}\nComputer choice: {computer_choice}\nWinner: {result}")

    def determine_winner(self, player_choice, computer_choice):
        if player_choice == computer_choice:
            return "Draw"
        elif (player_choice == "Rock" and computer_choice == "Scissors") or \
             (player_choice == "Paper" and computer_choice == "Rock") or \
             (player_choice == "Scissors" and computer_choice == "Paper"):
            return "Player"
        else:
            return "Computer"

    def update_scoreboard(self):
        self.label_score.config(text=f"Player: {self.player_score} | Computer: {self.computer_score}")

def main():
    root = tk.Tk()
    app = RockPaperScissors(root)
    root.mainloop()

if __name__ == "__main__":
    main()