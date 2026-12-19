# Simple Calculator using Functions

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None
    return a / b

def main():
    while True:
        print("\n--- SIMPLE CALCULATOR ---")
        print("1. Addition  2. Subtraction  3. Multiplication  4. Division  5. Exit")
        choice = input("Choose an operation: ").strip()

        if choice == "5":
            break
        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice.")
            continue

        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
        except ValueError:
            print("Enter valid numbers.")
            continue

        if choice == "1":
            result = add(a, b)
        elif choice == "2":
            result = subtract(a, b)
        elif choice == "3":
            result = multiply(a, b)
        else:
            result = divide(a, b)

        print("Cannot divide by zero." if result is None else f"Result: {result}")

if __name__ == "__main__":
    main()
