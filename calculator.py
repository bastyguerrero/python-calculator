# ==========================================
# BEGINNER PYTHON CALCULATOR
# Version 2.0
# ==========================================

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

    print("\n" + "=" * 40)
    print("          PYTHON CALCULATOR")
    print("=" * 40)
    print("  1. Addition          (+)")
    print("  2. Subtraction       (-)")
    print("  3. Multiplication    (*)")
    print("  4. Division          (/)")
    print("-" * 40)
    print("  5. View History")
    print("  6. Clear History")
    print("  7. Exit")
    print("=" * 40)

# Function to display calculation history
def display_history(history):

    print("\n" + "=" * 40)
    print("          CALCULATION HISTORY")
    print("=" * 40)

    if not history:
        print("  No calculations yet!")

    else:
        for index, calculation in enumerate(history, start=1):
            print(f"  {index}. {calculation}")

    print("=" * 40)

# Function to clear calculation history
def clear_history(history):

    if not history:
        print("\nThere is no history to clear.")
        return

    confirmation = input(
        "\nAre you sure you want to clear history? (y/n): "
    ).strip().lower()

    if confirmation == "y":

        history.clear()
        print("Calculation history cleared!")

    elif confirmation == "n":

        print("History was not cleared.")

    else:

        print("Invalid confirmation. History was not cleared.")

# Main function
def main():

    history = []

    operators = {
        "1": "+",
        "2": "-",
        "3": "*",
        "4": "/"
    }

    while True:

        display_menu()

        choice = input("\nChoose an option (1-7): ").strip()

        # Exit the calculator
        if choice == "7":

            print("\nThank you for using Python Calculator!")
            print("Goodbye!")
            break

        # View calculation history
        elif choice == "5":

            display_history(history)

            input("\nPress Enter to continue...")

        # Clear calculation history
        elif choice == "6":

            clear_history(history)

            input("\nPress Enter to continue...")

        # Check whether the menu choice is valid
        elif choice not in operators:

            print("\nInvalid choice! Please select 1-7.")

        else:

            try:

                # Get numbers from the user
                num1 = float(input("Enter the first number: "))
                num2 = float(input("Enter the second number: "))

                # Get the selected operator
                operator = operators[choice]

                # Perform calculation
                result = calculate(num1, operator, num2)

            except ZeroDivisionError:

                print("\nError: Cannot divide by zero!")

            except ValueError:

                print("\nError: Please enter valid numbers.")

            else:

                # Format numbers for cleaner output
                calculation = (
                    f"{num1:g} {operator} {num2:g} = {result:g}"
                )

                # Save calculation history
                history.append(calculation)

                print("\n" + "-" * 40)
                print(f"  Result: {result:g}")
                print("-" * 40)

            input("\nPress Enter to return to the menu...")

# Run the program
if __name__ == "__main__":
    main()