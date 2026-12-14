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
    print("5. Exit")
    print("==============================")

# Main function
def main():

    while True:

        display_menu()

        choice = input("Choose an option (1-5): ").strip()

        # Exit the calculator
        if choice == "5":
            print("Thank you for using the calculator!")
            break

        # Match menu choices with operators
        operators = {
            "1": "+",
            "2": "-",
            "3": "*",
            "4": "/"
        }

        # Check if the menu choice is valid
        if choice not in operators:
            print("Invalid choice! Please choose 1-5.")
            continue

        try:
            # Get numbers from the user
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))

            # Perform calculation
            operator = operators[choice]
            result = calculate(num1, operator, num2)

        except ZeroDivisionError:
            print("Error: Cannot divide by zero!")

        except ValueError:
            print("Error: Please enter valid numbers.")

        else:
            print(f"\nResult: {result}")

        input("\nPress Enter to return to the menu...")

# Run the program
if __name__ == "__main__":
    main()