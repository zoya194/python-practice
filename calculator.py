print("---- Calculator ----")

a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    print("Result =", a + b)

elif operator == "-":
    print("Result =", a - b)

elif operator == "*":
    print("Result =", a * b)

elif operator == "/":
    print("Result =", a / b)

else:
    print("Error: Invalid operator")