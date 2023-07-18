def is_valid_credit_card(number):
    # Convert the credit card number to a string for easier manipulation
    num_str = str(number)

    # Check if the number is the correct length for a credit card
    if not 13 <= len(num_str) <= 16:
        return False

    # Use Luhn's algorithm to validate the credit card number
    total = 0
    reverse_num_str = num_str[::-1]  # Reverse the number string
    for i, digit in enumerate(reverse_num_str):
        num = int(digit)
        if i % 2 != 0:
            num *= 2
            if num > 9:
                num = num % 10 + num // 10
        total += num

    return total % 10 == 0


def get_credit_card_network(number):
    num_str = str(number)

    if len(num_str) == 15 and num_str[:2] in ['34', '37']:
        return "American Express"
    elif len(num_str) == 16 and 51 <= int(num_str[:2]) <= 55:
        return "MasterCard"
    elif len(num_str) in [13, 16] and num_str[0] == '4':
        return "Visa"
    elif len(num_str) == 16 and num_str[:4] == '6011':
        return "Discover"
    else:
        return "Unknown"


def main():
    try:
        credit_card_number = int(input("Enter your credit card number: "))
        if is_valid_credit_card(credit_card_number):
            network = get_credit_card_network(credit_card_number)
            print(f"Card network: {network}")
        else:
            print("Invalid credit card number.")
    except ValueError:
        print("Invalid input. Please enter a valid credit card number.")


if __name__ == "__main__":
    main()
