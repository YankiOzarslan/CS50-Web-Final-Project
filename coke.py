def main():
    price = 50  # Kola ücreti (kuruş cinsinden)
    inserted = 0

    while inserted < price:
        print(f"Amount Due: {price - inserted}")
        try:
            coin = int(input("Insert Coin (5, 10, or 25): "))
        except ValueError:
            print("Please insert a valid number.")
            continue

        if coin in [5, 10, 25]:
            inserted += coin
        else:
            print("Invalid coin. Please insert 5, 10, or 25 cents.")

    change = inserted - price
    print(f"Change Owed: {change}")

if __name__ == "__main__":
    main()
