operator = input("Enter a operator (+ - * /): ")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print(f"You entered: {num1} {operator} {num2}")

if operator == "+":
    result = num1 + num2 
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    result = num1 / num2
print(f"Result: {result}")
