
"""
PROJECT 01: CALCMATE
Interactive Calculator & Unit Converter

InternCircle - Python Programming
"""

# ==========================================
# 1. CONVERSION FACTORS
# ==========================================

CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
    "celsius_multiplier": 9 / 5,
    "celsius_offset": 32
}


# ==========================================
# 2. INPUT VALIDATION
# ==========================================

def read_number(prompt):
    """Read a valid number without crashing."""

    while True:
        try:
            value = input(prompt).strip()

            if value == "":
                print("Input cannot be empty. Please enter a number.")
                continue

            return float(value)

        except ValueError:
            print("Invalid input! Enter a number like 12 or 3.5.")


# ==========================================
# 3. ARITHMETIC FUNCTIONS
# ==========================================

def add(a, b):
    """Perform addition."""
    return a + b


def subtract(a, b):
    """Perform subtraction."""
    return a - b


def multiply(a, b):
    """Perform multiplication."""
    return a * b


def divide(a, b):
    """Perform division safely."""

    if b == 0:
        return "Cannot divide by zero."

    return a / b


# ==========================================
# 4. UNIT CONVERSION FUNCTIONS
# ==========================================

def km_to_miles(km):
    """Convert kilometres into miles."""

    return km * CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    """Convert Celsius into Fahrenheit."""

    return (
        celsius * CONVERSION_FACTORS["celsius_multiplier"]
        + CONVERSION_FACTORS["celsius_offset"]
    )


def kg_to_pounds(kg):
    """Convert kilograms into pounds."""

    return kg * CONVERSION_FACTORS["kg_to_pounds"]


# ==========================================
# 5. CURRENCY CONVERSION FUNCTION
# ==========================================

def currency_converter(amount, exchange_rate):
    """Convert currency using the supplied exchange rate."""

    return amount * exchange_rate


# ==========================================
# 6. CALCULATOR MENU
# ==========================================

def calculator_menu():

    print("\n--- CALCULATOR ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Choose an operation (1-4): ").strip()

    if choice not in ("1", "2", "3", "4"):
        print("Invalid choice. Please select from 1 to 4.")
        return

    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")

    if choice == "1":
        result = add(a, b)

    elif choice == "2":
        result = subtract(a, b)

    elif choice == "3":
        result = multiply(a, b)

    else:
        result = divide(a, b)

    print("Result:", result)


# ==========================================
# 7. UNIT CONVERTER MENU
# ==========================================

def unit_converter_menu():

    while True:

        print("\n--- UNIT CONVERTER ---")
        print("1. Kilometres to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Back to Main Menu")

        choice = input("Choose a conversion (1-4): ").strip()

        if choice == "1":

            km = read_number("Enter distance in kilometres: ")
            result = km_to_miles(km)

            print(f"{km} km = {result:.5f} miles")

        elif choice == "2":

            celsius = read_number("Enter temperature in Celsius: ")
            result = celsius_to_fahrenheit(celsius)

            print(f"{celsius} Celsius = {result:.2f} Fahrenheit")

        elif choice == "3":

            kg = read_number("Enter weight in kilograms: ")
            result = kg_to_pounds(kg)

            print(f"{kg} kg = {result:.5f} pounds")

        elif choice == "4":

            print("Returning to main menu...")
            break

        else:

            print("Invalid choice. Please select from 1 to 4.")


# ==========================================
# 8. CURRENCY CONVERTER MENU
# ==========================================

def currency_menu():

    print("\n--- CURRENCY CONVERTER ---")

    from_currency = input("Convert from (example: USD): ").strip().upper()
    to_currency = input("Convert to (example: INR): ").strip().upper()

    if not from_currency or not to_currency:
        print("Currency codes cannot be empty.")
        return

    amount = read_number("Enter amount: ")

    exchange_rate = read_number(
        "Enter exchange rate (1 source currency = ? target currency): "
    )

    if exchange_rate <= 0:
        print("Exchange rate must be greater than zero.")
        return

    result = currency_converter(amount, exchange_rate)

    print(
        f"{amount} {from_currency} = "
        f"{result:.2f} {to_currency}"
    )


# ==========================================
# 9. CONVERSION MENU
# ==========================================

def conversion_menu():

    while True:

        print("\n--- CONVERSIONS ---")
        print("1. Unit Conversion")
        print("2. Currency Conversion")
        print("3. Back to Main Menu")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            unit_converter_menu()

        elif choice == "2":
            currency_menu()

        elif choice == "3":
            break

        else:
            print("Invalid choice. Please select from 1 to 3.")


# ==========================================
# 10. MAIN MENU
# ==========================================

def main():

    while True:

        print("\n========================================")
        print("              CALCMATE")
        print("  Interactive Calculator & Converter")
        print("========================================")

        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Conversions")
        print("6. Quit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":

            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            print("Result:", add(a, b))

        elif choice == "2":

            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            print("Result:", subtract(a, b))

        elif choice == "3":

            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            print("Result:", multiply(a, b))

        elif choice == "4":

            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")
            print("Result:", divide(a, b))

        elif choice == "5":

            conversion_menu()

        elif choice == "6":

            print("\nThank you for using CalcMate!")
            print("Goodbye!")
            break

        else:

            print("Invalid choice. Please select from 1 to 6.")


# ==========================================
# 11. PROGRAM STARTING POINT
# ==========================================

if __name__ == "__main__":
    main()
