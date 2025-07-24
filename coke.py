def main():
    due=50
    while due >0:
        print(f"Ammount Due:{due}")
        coin=int(input("Insert Coin:"))
        if coin in[25,10,5]:
            due -= coin
        else:
            print("Invalid coin")

    print(f"Change Owed: {abs(due)}")

main()
