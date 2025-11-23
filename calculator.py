++print("Welcome to Khaloud's Calculator 💖")

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print("Choose an operation:")
print("+ for addition")
print("- for subtraction")
print("* for multiplication")
print("/ for division")

operation = input("Enter your choice: ")

if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Cannot divide by zero"
else:
    result = "Invalid operation"

print("Result:", result)