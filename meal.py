def main():
    time_input = input("Time: ").strip()
    try:
        time_decimal = convert(time_input)

        if 7 <= time_decimal <= 8:
            print("breakfast time")
        elif 12 <= time_decimal <= 13:
            print("lunch time")
        elif 18 <= time_decimal <= 19:
            print("dinner time")
    except ValueError:
        print("Invalid time format. Please use HH:MM.")


def convert(time):
    # Parse the time into hours and minutes.
    if ":" not in time:
        raise ValueError("Missing ':' in time input")

    hours, minutes = time.split(":")
    hours = int(hours)
    minutes = int(minutes)

    # Calculate the decimal form of time.
    decimal_time = hours + minutes / 60

    # Return the calculated value.
    return decimal_time


if __name__ == "__main__":
    main()
