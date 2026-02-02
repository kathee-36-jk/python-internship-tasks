


import sys
import time


def slow_print(text):
    """Print text slowly for better UI"""
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.01)
    print()

def get_number(message):
    """Safely take numeric input from user"""
    while True:
        try:
            num = float(input(message))
            return num
        except ValueError:
            print("❌ Invalid input! Please enter a number.")


def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return None
    return a / b

def show_menu():
    print("\n==============================")
    print("        ADVANCED CALCULATOR")
    print("==============================")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    print("==============================")

def main():
    slow_print("Welcome to Advanced Calculator Program")
    slow_print("Developed for Python Internship\n")

    while True:
        show_menu()

        choice = input("Enter your choice (1-5): ")

        if choice == "5":
            slow_print("Thank you for using the calculator!")
            slow_print("Exiting program...")
            sys.exit()

        if choice not in ["1", "2", "3", "4"]:
            print("❌ Invalid choice! Please select from menu.")
            continue

        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        if choice == "1":
            result = addition(num1, num2)
            print(f"✅ Result (Addition): {result}")

        elif choice == "2":
            result = subtraction(num1, num2)
            print(f"✅ Result (Subtraction): {result}")

        elif choice == "3":
            result = multiplication(num1, num2)
            print(f"✅ Result (Multiplication): {result}")

        elif choice == "4":
            result = division(num1, num2)
            if result is None:
                print("❌ Error: Division by zero is not allowed.")
            else:
                print(f"✅ Result (Division): {result}")

        print("\n--------------------------------")


if __name__ == "__main__":
    main()
