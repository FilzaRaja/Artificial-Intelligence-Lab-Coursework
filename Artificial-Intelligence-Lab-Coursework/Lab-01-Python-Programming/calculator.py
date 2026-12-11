def menu():
    print("CalCulator")
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Factorial")
    print("6.x^y (Power)")
    print("7.Log (Base 10)")
    print("8.Natural Log (ln)")
    print("9.Quit")
    return input("Enter Choice: ")

def addition():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print(f"Result: {a} + {b} = {a + b}")

def subtraction():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print(f"Result: {a} - {b} = {a - b}")

def multiplication():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print(f"Result: {a} * {b} = {a * b}")

def division():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    if b != 0:
        print(f"Result: {a} / {b} = {a / b}")
    else:
        print("Error: Division by zero is not allowed.")

def factorial():
    n = int(input("Enter a number: "))
    if n < 0:
        print("Error: Factorial of a negative number is not defined.")
        return
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    print(f"Factorial of {n} is {fact}")

def power():
    x = float(input("Enter base: "))
    y = float(input("Enter exponent: "))
    result = 1
    for _ in range(int(y)):
        result *= x
    print(f"Result: {x}^{y} = {result}")

def log():
    x = float(input("Enter a number: "))
    if x > 0:
        count = 0
        while x >= 10:
            x /= 10
            count += 1
        print(f"Log base 10 is approximately {count}")
    else:
        print("Error: Logarithm of non-positive number is not defined.")

def natural_log():
    x = float(input("Enter a number: "))
    if x > 0:
        count = 0
        while x > 1:
            x /= 2.718
            count += 1
        print(f"Natural Log (ln) is approximately {count}")
    else:
        print("Error: Natural logarithm of non-positive number is not defined.")

while True:
    choice = menu()
    if choice == '1':
        addition()
    elif choice == '2':
        subtraction()
    elif choice == '3':
        multiplication()
    elif choice == '4':
        division()
    elif choice == '5':
        factorial()
    elif choice == '6':
        power()
    elif choice == '7':
        log()
    elif choice == '8':
        natural_log()
    elif choice == '9':
        print("Exiting Calculator")
        break
    else:
        print("Invalid choice. Please enter a number between 1-9.")
