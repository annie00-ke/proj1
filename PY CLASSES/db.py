operator= "+", "-", "*", "/"

num = input("Enter first number: ")
num2 = input("Enter second number: ")
op = input("Enter operator (+, -, *, /): ")
if op == "+":
    print(f"{num} + {num2} = {int(num) + int(num2)}")  
elif op == "-":
    print(f"{num} - {num2} = {int(num) - int(num2)}")
elif op == "*":
    print(f"{num} * {num2} = {int(num) * int(num2)}")  
elif op == "/":
    print(f"{num} / {num2} = {int(num) / int(num2)}")
# Simple calculator that performs basic arithmetic operations 
    