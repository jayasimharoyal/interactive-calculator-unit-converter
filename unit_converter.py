def run_unit_converter():
    while True:
        print("\n--- UNIT CONVERTER ---")
        print("1. Length (meters and kilometers)")
        print("2. Weight (kilograms and grams)")
        print("3. Temperature (Celsius and Fahrenheit)")
        print("4. Back to main menu")

        choice = input("Choose a category (1-4): ").strip()

        try:
            if choice == "1":
                value = float(input("Enter value: "))
                direction = input("Type '1' for meters to kilometers or '2' for kilometers to meters: ").strip()

                if direction == "1":
                    print("Result:", value / 1000, "km")
                elif direction == "2":
                    print("Result:", value * 1000, "m")
                else:
                    print("Invalid conversion choice.")

            elif choice == "2":
                value = float(input("Enter value: "))
                direction = input("Type '1' for kilograms to grams or '2' for grams to kilograms: ").strip()

                if direction == "1":
                    print("Result:", value * 1000, "g")
                elif direction == "2":
                    print("Result:", value / 1000, "kg")
                else:
                    print("Invalid conversion choice.")

            elif choice == "3":
                value = float(input("Enter temperature: "))
                direction = input("Type '1' for Celsius to Fahrenheit or '2' for Fahrenheit to Celsius: ").strip()

                if direction == "1":
                    result = (value * 9 / 5) + 32
                    print("Result:", result, "°F")
                elif direction == "2":
                    result = (value - 32) * 5 / 9
                    print("Result:", result, "°C")
                else:
                    print("Invalid conversion choice.")

            elif choice == "4":
                break
            else:
                print("Invalid choice. Please select 1, 2, 3, or 4.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")
run_unit_converter()