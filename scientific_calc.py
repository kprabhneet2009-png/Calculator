# functions that are in the code:-
# addition
# subtraction
# multiplication
# division
# exponentiation
# exit


print("Welcome to the Scientific Calculator!")

def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a * b

def divide(a,b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

def power(a,b):
    if b < 0:
        return "Error: Negative exponent is not supported."
    else:
        return a ** b

def op():
    print("Available operations:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Exit")

op()

while True:
    operation=int(input("Please select an operation (1-6): "))
    if operation == 6:
        print("Exiting the calculator. Goodbye!")
        break

    elif operation < 1 or operation > 6:
        print("Invalid operation. Please select a valid operation (1-6).")
    else:
        a=float(input("enter first number:"))
        b=float(input("enter second number:"))

        if operation == 1:
            result = add(a,b)
            print("Result:", result)
        elif operation == 2:
            result = subtract(a,b)
            print("Result:", result)
        elif operation == 3:
            result = multiply(a,b)
            print("Result:", result)
        elif operation == 4:
            result = divide(a,b)
            print("Result:", result)
        elif operation == 5:
            result = power(a,b)
            print("Result:", result)
        else:
            print("Invalid operation selected.")

