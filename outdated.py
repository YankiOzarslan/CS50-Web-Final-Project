import sys
import inflect
from datetime import date
from datetime import datetime

p = inflect.engine()

def main():
    birth = input("Date of Birth: ")
    try:
        birth_date = datetime.strptime(birth, "%Y-%m-%d").date()
    except ValueError:
        sys.exit("Invalid date")

    today = date.today()
    delta = today - birth_date
    minutes = delta.days * 24 * 60

    words = p.number_to_words(minutes, andword="").capitalize()
    print(f"{words} minutes")

if __name__ == "__main__":
    main()
