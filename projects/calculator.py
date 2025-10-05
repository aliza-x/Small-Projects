operator = input("Enter an operator (+, -, *, /,%): ")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    result = num1 / num2
    result = round(result, 2)
elif operator == "%":
    result = num1 % num2
else:
    result = f"Invalid operator: {operator}"
    
print(f"result is {result}")