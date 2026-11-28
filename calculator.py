def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b

def main():
    operations = {"1": add, "2": subtract, "3": multiply, "4": divide}
    print("1. Add\n2. Subtract\n3. Multiply\n4. Divide")
    choice = input("Choose operation: ").strip()
    if choice not in operations:
        print("Invalid operation")
        return
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        print("Result:", operations[choice](a, b))
    except (ValueError, ZeroDivisionError) as exc:
        print("Invalid input:", exc)

if __name__ == "__main__":
    main()
