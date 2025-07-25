
import inflect
from datetime import datetime, date

def main():
    p = inflect.engine()

    dob = input("Date of Birth (YYYY-MM-DD): ")
    minutes = calculate_minutes(dob)
    if minutes is not None:
        words = p.number_to_words(minutes, andword="").capitalize()
        print(f"{words} minutes")

def calculate_minutes(birth_str):
    try:
        birth_date = datetime.strptime(birth_str, "%Y-%m-%d").date()
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return None

    today = date.today()
    days_passed = (today - birth_date).days
    return days_passed * 24 * 60

if __name__ == "__main__":
    main()
