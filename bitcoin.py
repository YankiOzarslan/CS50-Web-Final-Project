import sys
import requests

def main():
    # Check if exactly one command-line argument is provided
    if len(sys.argv) != 2:
        sys.exit("Missing command line argument")

    # Try to convert the argument to float
    try:
        amount = float(sys.argv[1])
    except ValueError:
        sys.exit("Command line argument is not a number")

    # Fetch Bitcoin price data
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
