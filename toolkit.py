import random

# Tool 1: Performs basic arithmetic (+, -, *, /) on two numbers chosen by the user.
def simple_calculator():
    print("\n--- Simple Calculator ---")
    try:
        num1 = float(input("Enter the first number: "))
        operator = input("Choose an operation (+, -, *, /): ").strip()
        num2 = float(input("Enter the second number: "))

        if operator == "+":
            print(f"Result: {num1} + {num2} = {num1 + num2}")
        elif operator == "-":
            print(f"Result: {num1} - {num2} = {num1 - num2}")
        elif operator == "*":
            print(f"Result: {num1} * {num2} = {num1 * num2}")
        elif operator == "/":
            if num2 == 0:
                print("Error: You cannot divide by zero.")
            else:
                print(f"Result: {num1} / {num2} = {round(num1 / num2, 2)}")
        else:
            print(f"Invalid operator '{operator}'. Please use +, -, *, or /.")
    except ValueError:
        print("Invalid input. Please enter valid numbers.")


# Tool 2: Manages a dynamic list of tasks where users can add, view, or remove items.
def todo_manager(tasks):
    while True:
        print("\n--- To-Do List Manager ---")
        print("1. View tasks")
        print("2. Add a task")
        print("3. Remove a completed task")
        print("4. Return to main menu")
        sub_choice = input("Select an action (1-4): ").strip()

        if sub_choice == "1":
            if not tasks:
                print("Your to-do list is currently empty.")
            else:
                print("\nYour Current Tasks:")
                for index, task in enumerate(tasks, start=1):
                    print(f"  {index}. {task}")
        elif sub_choice == "2":
            new_task = input("Enter the new task: ").strip()
            if new_task:
                tasks.append(new_task)
                print(f"Added '{new_task}' to your list!")
            else:
                print("Task cannot be empty.")
        elif sub_choice == "3":
            if not tasks:
                print("Nothing to remove—your to-do list is empty.")
            else:
                for index, task in enumerate(tasks, start=1):
                    print(f"  {index}. {task}")
                try:
                    task_num = int(input("Enter the task number to remove: "))
                    if 1 <= task_num <= len(tasks):
                        removed = tasks.pop(task_num - 1)
                        print(f"Completed and removed: '{removed}'")
                    else:
                        print("That task number does not exist.")
                except ValueError:
                    print("Please enter a valid task number.")
        elif sub_choice == "4":
            break
        else:
            print("Invalid option. Please choose 1, 2, 3, or 4.")


# Tool 3: Lets the user guess a secret random number between 1 and 20 using a loop and hints.
def guessing_game():
    print("\n--- Number Guessing Game ---")
    secret = random.randint(1, 20)
    attempts = 0
    print("I am thinking of a number between 1 and 20. Can you guess it?")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < 1 or guess > 20:
                print("Out of range! Stay between 1 and 20.")
            elif guess < secret:
                print(f"{guess} is too low! Try a higher number.")
            elif guess > secret:
                print(f"{guess} is too high! Try a lower number.")
            else:
                print(f"Spot on! You guessed {secret} in {attempts} attempt(s)!")
                break
        except ValueError:
            print("Please enter a whole number.")


# Main program loop that routes user choices until Quit is selected.
def main():
    todo_tasks = []
    print("Welcome to your Personal Mini-Toolkit!")

    while True:
        print("\n====================================")
        print("      PERSONAL MINI-TOOLKIT")
        print("====================================")
        print("1. Simple Calculator")
        print("2. To-Do List Manager")
        print("3. Number Guessing Game")
        print("4. Quit")
        print("------------------------------------")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            simple_calculator()
        elif choice == "2":
            todo_manager(todo_tasks)
        elif choice == "3":
            guessing_game()
        elif choice == "4":
            print("\nThanks for using the Personal Mini-Toolkit. Goodbye!")
            break
        else:
            print(f"\n'{choice}' is not on the menu. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()
