#Building a calculator on own logic with no help
print("Hello user, Wanna calculate anything?")
choice = "Y"

while choice == 'Y':
    result = None 
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number:"))
    operator = input("Enter the operator: ")
    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '%':
        result = num1 % num2
    elif operator == '/': 
        if num2 != 0:
            result = num1 / num2
        else:
            print("Division by zero is Invalid...")
    else:
        print("Invalid operator!...")

    if result != None:
        print("Your result is: ", result)
    else:
        print("No Answer!...")
    choice = str(input ("Wanna do more calculations!...(Y/N): ")).upper()