# ==================================
# BEGINNER PYTHON CALCULATOR
# ==================================

# Function to perform calculations
def calculate(num1, operator, num2):

    if operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":
        return num1 / num2

    else:
        raise ValueError("Invalid operator!")

# Function to display the menu
def display_menu():

    print("\n==============================")
    print("      PYTHON CALCULATOR")
    print("==============================")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. View Calculation History")
    print("6. Exit")
    print("==============================")

# Function to display calculation history
def display_history(history):

    print("\n===== CALCULATION HISTORY =====")

    if not history:
        print("No calculations yet!")

    else:
        for index, calculation in enumerate(history, start=1):
            print(f"{index}. {calculation}")

# Main function
def main():

    # Store previous calculations
    history = []

    while True:

        display_menu()

        choice = input("Choose an option (1-6): ").strip()

        # Exit the calculator
        if choice == "6":
            print("Thank you for using the calculator!")
            break

        # View calculation history
        if choice == "5":
            display_history(history)
            input("\nPress Enter to return to the menu...")
            continue

        # Match menu choices with operators
        operators = {
            "1": "+",
            "2": "-",
            "3": "*",
            "4": "/"
        }

        # Check if the choice is valid
        if choice not in operators:
            print("Invalid choice! Please choose 1-6.")
            continue

        try:
            # Get numbers from the user
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))

            # Get the selected operator
            operator = operators[choice]

            # Perform calculation
            result = calculate(num1, operator, num2)

        except ZeroDivisionError:
            print("Error: Cannot divide by zero!")

        except ValueError:
            print("Error: Please enter valid numbers.")

        else:
            # Save successful calculation
            calculation = f"{num1} {operator} {num2} = {result}"
            history.append(calculation)

            print(f"\nResult: {result}")

        input("\nPress Enter to return to the menu...")

# Run the program
if __name__ == "__main__":
    main()