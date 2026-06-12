#functions print answer directly to console
def add(a, b):
    print(a + b)
def subtract(a, b):
    print(a - b)
def multiply(a, b):
    print(a * b)
def divide(a, b):
    print(a / b)

#user input
a = float(input("Enter first number: "))
op = input("Enter operator (+, -, *, /): ")

b = float(input("Enter second number: "))
#if-else statement
if op == "+":
    add(a, b)
elif op == "-":
    subtract(a, b)
elif op == "*":
    multiply(a, b)
elif op == "/":
    divide(a, b)
else:
    print("Invalid operator")