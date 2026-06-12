import calendar
import random
import this
import base64
import math
def sa(a, b, op):
    x = a - b
    c = a + b
    if op == "+":
        return c
    elif op == "-":
        return c
    else:
        return 0
def md(a, b, op):
    c = a * b
    answer = a / b
    if op == "*":
        return c
    elif op == "/":
        return answer
    else:
        return 0
def mod(a, b):
    c = a % b
    return c
def lambertWFunction(w, b):
    c = math.e * w
    if c == b:
        return "we^w = z"
    else:
        return "we^W != z"


a = float(input("Enter first number: "))
op = input("Enter operator: ")
b = float(input("Enter second number: "))

if op == "+":
    print(f"You entered {a} {op} {b}")
    print(f"The answer is:")
    print(sa(a, b, op))
elif op == "-":
    print(f"You entered {a} {op} {b}")
    print(f"The answer is:")
    print(sa(a, b, op))
elif op == "*":
    print(f"You entered {a} {op} {b}")
    print(f"The answer is:")
    print(md(a, b, op))
elif op == "/":
    print(f"You entered {a} {op} {b}")
    print(f"The answer is:")
    print(md(a, b, op))
else:
    print("Invalid operator")