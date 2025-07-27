import sys
import requests

def main():
    # Ensure the user provided exactly one command-line argument
    if len(sys.argv) != 2:
        sys.exit("Missing command line argument")

    # Try to convert the argument to a float (i.e., number of bitcoins)
    try:
        amount = float(sys.argv[1])
    except ValueError:
        sys.exit("Command line argument is not a number")

    # Try to fetch Bitcoin price from CoinDesk API
    try:
        response = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
        data = response.json()
        price = data["bpi"]["USD"]["rate_float"]
        total = amount * price
        print(f"${total:,.4f}")
    except requests.RequestException:
        sys.exit("Error fetching data")

if __name__ == "__main__":
    main()
