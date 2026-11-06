

def main():
    while True:
        print("\n===== Python Calculator =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Percentage")
        print("8. Exit")

        choice = input("Choose an option (1-8): ")

        if choice == "8":
            print("Thank you for using Calculator!")
            break
        elif choice in ["1", "2", "3", "4", "5", "6", "7"]:
            print("Operation selected successfully.")
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
     main()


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

    return x ** 0.5
