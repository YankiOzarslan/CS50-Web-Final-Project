import requests
import sys

def main():
    try:
        bitcoin_amount = float(input("How many Bitcoins do you want to buy? "))
    except ValueError:
        sys.exit("Invalid input. Must be a number.")

    try:
        response = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
        response.raise_for_status()  # HTTP hatalarını kontrol et
        data = response.json()
        rate = data["bpi"]["USD"]["rate_float"]
        total = bitcoin_amount * rate
        print(f"${total:,.4f}")
    except requests.RequestException:
        sys.exit("Error fetching data from CoinDesk.")

if __name__ == "__main__":
    main()
