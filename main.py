import calculator_newpy
import unit_converter
import currency_converter

while True:
    print("\n===== INTERACTIVE CALCULATOR =====")
    print("1. Calculator")
    print("2. Unit Converter")
    print("3. Currency Converter")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        calculator_numpy.run_calculator()
        # Calculator module

    elif choice == "2":
        print("Opening Unit Converter...")
        # Unit converter module

    elif choice == "3":
        print("Opening Currency Converter...")
        # Currency converter module

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
