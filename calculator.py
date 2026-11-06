"""A menu-driven command-line calculator."""

import math


def add(x, y):
    return x + y


def subtract(x, y):
    return x - y


def multiply(x, y):
    return x * y


def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero.")
    return x / y


def power(x, y):
    return x ** y


def percentage(value, percent):
    return value * percent / 100


def sqrt_value(x):
    if x < 0:
        raise ValueError("Square root is not defined for negative numbers.")
    return math.sqrt(x)


def _read_number(prompt):
    """Read a number from the terminal, raising ValueError for invalid input."""
    return float(input(prompt))


def _perform_operation(choice):
    """Read operands, perform the selected operation, and return its result."""
    if choice == "6":
        return sqrt_value(_read_number("Enter a number: "))

    if choice == "7":
        value = _read_number("Enter the value: ")
        percent = _read_number("Enter the percentage: ")
        return percentage(value, percent)

    x = _read_number("Enter the first number: ")
    y = _read_number("Enter the second number: ")
    operations = {
        "1": add,
        "2": subtract,
        "3": multiply,
        "4": divide,
        "5": power,
    }
    return operations[choice](x, y)


def main():
    menu = (
        "\n===== Python Calculator =====\n"
        "1. Addition\n"
        "2. Subtraction\n"
        "3. Multiplication\n"
        "4. Division\n"
        "5. Power\n"
        "6. Square Root\n"
        "7. Percentage\n"
        "8. Exit"
    )

    while True:
        print(menu)
        choice = input("Choose an option (1-8): ").strip()

        if choice == "8":
            print("Thank you for using Calculator!")
            return
        if choice not in {"1", "2", "3", "4", "5", "6", "7"}:
            print("Invalid choice. Please try again.")
            continue

        try:
            result = _perform_operation(choice)
        except ValueError as error:
            print(f"Error: {error}")
            continue

        print(f"Result: {result:g}")


if __name__ == "__main__":
    main()
