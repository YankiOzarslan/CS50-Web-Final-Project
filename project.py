def kg_to_lb(kg):
    """Converts a value from Kilograms (kg) to Pounds (lb). Uses 1 kg = 2.20462 lb."""
    # Ensure input is positive; return 0 otherwise.
    if kg <= 0:
        return 0.0
    # Rounding to two decimal places is standard for conversions.
    return round(kg * 2.20462, 2)

def lb_to_kg(lb):
    """Converts a value from Pounds (lb) to Kilograms (kg). Uses 1 lb = 0.453592 kg."""
    # Ensure input is positive.
    if lb <= 0:
        return 0.0
    return round(lb * 0.453592, 2)

def get_input():
    """Handles all user input validation for value and unit."""
    while True:
        try:
            # Get the weight value
            value = float(input("Enter weight value: "))
            if value < 0:
                # Treat negative numbers as invalid input
                raise ValueError
            break
        except ValueError:
            print("Invalid input. Please enter a positive number.")

    while True:
        # Get the unit (kg or lb)
        unit = input("Enter unit (kg or lb): ").strip().lower()
        if unit in ["kg", "lb"]:
            break
        else:
            print("Invalid unit. Must be 'kg' or 'lb'.")

    return value, unit

def main():
    """Main execution function for the Weight Converter tool."""
    print("\n--- Simple Weight Unit Converter ---")

    # Fetch the validated input
    value, unit = get_input()

    converted_result = 0.0
    target_unit = ""

    if unit == "kg":
        converted_result = kg_to_lb(value)
        target_unit = "lb"
        print(f"\nResult: {value} kg is equal to {converted_result} {target_unit}")

    elif unit == "lb":
        converted_result = lb_to_kg(value)
        target_unit = "kg"
        print(f"\nResult: {value} lb is equal to {converted_result} {target_unit}")

    # No 'else' block needed here since get_input ensures valid unit.

if __name__ == "__main__":
    main()
