import tkinter as tk
from tkinter import messagebox
import random

class NumberGuessingGameUI:
    def __init__(self, master):
        self.master = master
        master.title("🎯 Number Guessing Game")
        master.geometry("400x300")
        master.resizable(False, False)
        self.secret_number = random.randint(1, 100)
        self.attempts = 0
        self.max_attempts = 10

        self.emoji_label = tk.Label(master, text="🎯", font=("Arial", 32))
        self.emoji_label.pack(pady=10)

        self.info_label = tk.Label(master, text="I'm thinking of a number between 1 and 100.", font=("Arial", 12))
        self.info_label.pack()

        self.attempts_label = tk.Label(master, text=f"Attempts: 0/{self.max_attempts}", font=("Arial", 12))
        self.attempts_label.pack(pady=5)

        self.guess_entry = tk.Entry(master, font=("Arial", 14))
        self.guess_entry.pack(pady=5)
        self.guess_entry.bind('<Return>', self.check_guess)

        self.result_label = tk.Label(master, text="", font=("Arial", 14))
        self.result_label.pack(pady=5)

        self.guess_button = tk.Button(master, text="Guess", command=self.check_guess, font=("Arial", 12))
        self.guess_button.pack(pady=5)

        self.reset_button = tk.Button(master, text="Restart", command=self.reset_game, font=("Arial", 12))
        self.reset_button.pack(pady=5)

    def check_guess(self, event=None):
        guess = self.guess_entry.get()
        if not guess.isdigit():
            self.result_label.config(text="❌ Please enter a valid number.", fg="red")
            return
        guess = int(guess)
        if guess < 1 or guess > 100:
            self.result_label.config(text="⚠️ Enter a number 1-100.", fg="orange")
            return
        self.attempts += 1
        self.attempts_label.config(text=f"Attempts: {self.attempts}/{self.max_attempts}")
        if guess == self.secret_number:
            self.result_label.config(text=f"🎉 Correct! {self.secret_number} was the number!", fg="green")
            messagebox.showinfo("Winner!", f"🎉 You guessed the number in {self.attempts} attempts!")
            self.guess_button.config(state="disabled")
        elif guess < self.secret_number:
            self.result_label.config(text="📈 Too low! Try higher.", fg="blue")
        else:
            self.result_label.config(text="📉 Too high! Try lower.", fg="purple")
        if self.attempts == self.max_attempts and guess != self.secret_number:
            self.result_label.config(text=f"💔 Game Over! Number was {self.secret_number}.", fg="red")
            messagebox.showinfo("Game Over", f"💔 Game Over! The number was {self.secret_number}.")
            self.guess_button.config(state="disabled")

    def reset_game(self):
        self.secret_number = random.randint(1, 100)
        self.attempts = 0
        self.attempts_label.config(text=f"Attempts: 0/{self.max_attempts}")
        self.result_label.config(text="")
        self.guess_entry.delete(0, tk.END)
        self.guess_button.config(state="normal")

if __name__ == "__main__":
    root = tk.Tk()
    game_ui = NumberGuessingGameUI(root)
    root.mainloop()
