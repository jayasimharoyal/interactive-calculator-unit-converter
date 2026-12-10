def run_calculator():
    print("\n--- CALCULATOR ---")

    try:
        num1 = float(input("Enter the first number: "))
        operator = input("Choose an operation (+, -, *, /, %, **): ").strip()
        num2 = float(input("Enter the second number: "))

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                print("Error: Cannot divide by zero.")
                return
            result = num1 / num2
        elif operator == "%":
            if num2 == 0:
                print("Error: Cannot find modulus with zero.")
                return
            result = num1 % num2
        elif operator == "**":
            result = num1 ** num2
        else:
            print("Invalid operation.")
            return

        print("Result:", result)

    except ValueError:
        print("Invalid input. Please enter numbers only.")
run_calculator()
