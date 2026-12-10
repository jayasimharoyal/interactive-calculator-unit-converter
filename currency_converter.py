# Sample rates for learning purposes only.
# These are NOT live exchange rates. Update them before using for real conversions.
# Each value tells how many units of that currency equal 1 INR.
RATES_PER_INR = {
    "INR": 1.0,
    "USD": 0.012,
    "EUR": 0.011,
    "GBP": 0.0095,
}


def run_currency_converter():
    print("\n--- CURRENCY CONVERTER ---")
    print("Available currencies:", ", ".join(RATES_PER_INR.keys()))
    print("Note: Uses sample rates, not live market rates.")

    try:
        amount = float(input("Enter amount: "))
        if amount < 0:
            print("Amount cannot be negative.")
            return

        from_currency = input("Convert from (INR/USD/EUR/GBP): ").strip().upper()
        to_currency = input("Convert to (INR/USD/EUR/GBP): ").strip().upper()

        if from_currency not in RATES_PER_INR or to_currency not in RATES_PER_INR:
            print("Unsupported currency. Please choose from the listed currencies.")
            return

        # Convert the amount into INR, then from INR into the target currency.
        amount_in_inr = amount / RATES_PER_INR[from_currency]
        converted_amount = amount_in_inr * RATES_PER_INR[to_currency]

        print(f"{amount:.2f} {from_currency} = {converted_amount:.2f} {to_currency}")

    except ValueError:
        print("Invalid amount. Please enter a number.")
run_currency_converter()