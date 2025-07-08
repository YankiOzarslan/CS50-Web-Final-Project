def main():
    dollars = input("How much was the meal? ")
    percent = input("What percentage would you like to tip? ")
    tip = calculate_tip(dollars, percent)
    print(f"Leave ${tip:.2f}")

def calculate_tip(dollars, percent):
    # Remove $ and % symbols and convert to float and int
    amount = float(dollars.replace("$", ""))
    tip_percent = int(percent.replace("%", ""))
    return amount * tip_percent / 100

main()
