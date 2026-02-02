import random

number = random.randint(1, 100)
attempts = 5

print("Guess the number between 1 and 100")

while attempts > 0:
    guess = int(input("Enter your guess: "))
    attempts -= 1

    if guess == number:
        print("🎉 Congratulations! You guessed correctly.")
        break
    elif guess > number:
        print("Too High!")
    else:
        print("Too Low!")

    print("Remaining attempts:", attempts)

if attempts == 0:
    print("❌ Game Over! The number was:", number)
