# =================================================
# Advanced Number Guessing Game
# Python Development Internship - Codveda
# Intern Name: Kamaliya Jaydipsinh
# =================================================

import random
import time
import sys

# ---------- Utility Functions ----------
def slow_print(text, delay=0.02):
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(delay)
    print()

def get_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
            return value
        except ValueError:
            print("❌ Please enter a valid number!")

# ---------- Game Functions ----------
def show_rules():
    print("\n========== GAME RULES ==========")
    print("1. Computer will generate a number")
    print("2. You have limited attempts")
    print("3. You will get hints (High / Low)")
    print("4. Guess correctly to win")
    print("================================\n")

def play_game():
    number = random.randint(1, 100)
    attempts = 7
    score = 0

    slow_print("🎮 Game Started! Guess the number between 1 and 100")

    while attempts > 0:
        print(f"\nAttempts Left: {attempts}")
        guess = get_integer("Enter your guess: ")

        if guess == number:
            slow_print("🎉 Congratulations! You guessed it right!")
            score = attempts * 10
            print(f"🏆 Your Score: {score}")
            return
        elif guess > number:
            print("📉 Too High!")
        else:
            print("📈 Too Low!")

        attempts -= 1

    slow_print("\n❌ Game Over!")
    print("Correct Number was:", number)
    print("Better luck next time!")

# ---------- Main Menu ----------
def main_menu():
    while True:
        print("\n========== NUMBER GUESSING GAME ==========")
        print("1. Start Game")
        print("2. View Rules")
        print("3. Exit")
        print("=========================================")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            play_game()
        elif choice == "2":
            show_rules()
        elif choice == "3":
            slow_print("Thank you for playing!")
            sys.exit()
        else:
            print("❌ Invalid choice! Try again.")

# ---------- Program Start ----------
if __name__ == "__main__":
    slow_print("Welcome to Advanced Guessing Game")
    main_menu()
