import requests
import sys

def main():
    try:
        if len(sys.argv) == 2:
            try:
                bitcoin_price = requests.get("https://api.coindesk.com/v1/bpi/currentprice.json")
                bitcoin_price.raise_for_status()  
                bitcoin_price_usd = bitcoin_price.json()
                btc = float(bitcoin_price_usd["bpi"]["USD"]["rate_float"]) * float(sys.argv[1])
                print(f"${btc:,.4f}")

            except requests.RequestException:
                sys.exit("Error fetching data from API.")
        else:
            sys.exit("Missing command line argument")

    except ValueError:
        sys.exit("Command line argument is not a number")

main()
