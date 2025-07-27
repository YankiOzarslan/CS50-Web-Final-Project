import sys
import requests

def main():
    # 1. Komut satırı argümanını kontrol et
    if len(sys.argv) != 2:
        sys.exit("Missing command line argument")

    # 2. Komut satırı argümanı float mı?
    try:
        amount = float(sys.argv[1])
    except ValueError:
        sys.exit("Command line argument is not a number")

    # 3. Bitcoin fiyatını al ve çarp
    try:
        response = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
        response.raise_for_status()
        data = response.json()
        price = data["bpi"]["USD"]["rate_float"]
        total = amount * price
        print(f"${total:,.4f}")
    except requests.RequestException:
        sys.exit("Error fetching data")

if __name__ == "__main__":
    main()
