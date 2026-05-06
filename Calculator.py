num = float(input("Enter first number: "))

while True:
    operator = input("Enter operator or get the result (=): ").lower()
    if operator in ("=", "result", "get result", "equals"):
        print("Result:", num)
        break
    elif operator in ("+", "-", "*", "/", "add", "subtract", "multiply", "divide"):
        num2 = float(input("Enter second number: "))
        if operator in ("+", "add"):
            num += num2
        elif operator in ("-", "subtract"):
            num -= num2
        elif operator in ("*", "multiply"):
            num *= num2
        elif operator in ("/", "divide"):
            if num2 != 0:
                num /= num2
            else:
                print("Error: Division by zero is not allowed.")
    else:
        print("Invalid operator. Please try again.")