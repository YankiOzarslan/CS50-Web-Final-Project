import sys
import requests

def main():
    # Komut satırı argümanı kontrolü
    if len(sys.argv) != 2:
        sys.exit("Missing command line argument")

    # Argümanı sayıya çevir
    try:
        amount = float(sys.argv[1])
    except ValueError:
        sys.exit("Command line argument is not a number")

    # CoinDesk API'den veri al
    try:
        response = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
        response.raise_for_status()
        data = response.json()
        rate = data["bpi"]["USD"]["rate_float"]
        total = amount * rate
        print(f"${total:,.4f}")
    except requests.RequestException:
        sys.exit("Error fetching data")

if __name__ == "__main__":
    main()

