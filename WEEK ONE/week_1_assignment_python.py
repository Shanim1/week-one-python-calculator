# week_1_assignment.py
num1 = float(input("Enter the first number: "))

num2 = float(input("Enter the second number: "))

operation = input("Enter the mathematical operation (+, -, *, /): ")

if operation == "+":
    Result = num1 + num2
elif operation == "-":
    Result = num1 - num2
elif operation == "*":
    Result = num1 * num2
elif operation == "/":
    if num2 != 0:
        Result = num1 / num2
    else:
        print("Error: impossible")
        Result = None
else:
    print("Invalid operation.")
    Result = None

if Result is not None:
    print("Result:", Result)

    