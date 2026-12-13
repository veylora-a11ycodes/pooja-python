#date:13-12-2026

# Program: Simple Calculator using if, elif, and else

# Take the first number as input from the user and convert it to a decimal (float)
num1 = float(input("Enter first number: "))

# Ask the user to choose a mathematical operator (+, -, *, or /)
operator = input("Enter operator (+, -, *, /): ")

# Take the second number as input from the user
num2 = float(input("Enter second number: "))

# Check if the user chose addition
if operator == "+":
    print("Result:", num1 + num2)

# Check if the user chose subtraction
elif operator == "-":
    print("Result:", num1 - num2)

# Check if the user chose multiplication
elif operator == "*":
    print("Result:", num1 * num2)

# Check if the user chose division
elif operator == "/":
    # Make sure the second number is not zero before dividing
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Error: Cannot divide by zero.")

# Run this block if the user entered anything other than +, -, *, or /
else:
    print("Invalid operator.")
