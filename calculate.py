
# Interactive Calculator & Unit Converter

# Conversion factors
CONVERSIONS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}

# Safe number input
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

# Arithmetic functions
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

# Unit conversion functions
def km_to_miles(km):
    return km * CONVERSIONS["km_to_miles"]

def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32

def kg_to_pounds(kg):
    return kg * CONVERSIONS["kg_to_pounds"]

# Currency conversion
def currency_convert():
    amount = read_number("Enter amount: ")
    rate = read_number("Enter exchange rate: ")

    if rate <= 0:
        print("Exchange rate must be positive.")
    else:
        print("Converted amount:", amount * rate)

# Unit conversion menu
def unit_conversion():
    while True:
        print("\n--- UNIT CONVERSION ---")
        print("1. KM to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. KG to Pounds")
        print("4. Back to Main Menu")

        choice = input("Choose conversion: ").strip()

        if choice == "1":
            km = read_number("Enter kilometres: ")
            print("Miles:", km_to_miles(km))

        elif choice == "2":
            c = read_number("Enter Celsius: ")
            print("Fahrenheit:", celsius_to_fahrenheit(c))

        elif choice == "3":
            kg = read_number("Enter kilograms: ")
            print("Pounds:", kg_to_pounds(kg))

        elif choice == "4":
            break

        else:
            print("Invalid choice. Try again.")

# Main menu
def main():
    while True:
        print("\n===== CALCULATOR MENU =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Conversion")
        print("6. Currency Conversion")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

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
            unit_conversion()

        elif choice == "6":
            currency_convert()

        elif choice == "7":
            print("Thank you! Goodbye!")
            break

        else:
            print("Invalid choice. Select 1 to 7.")

# Start program
if __name__ == "__main__":
    main()
    