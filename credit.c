#include <stdio.h>
#include <cs50.h>

int main(void)
{
    long long credit_card_number;

    // Prompt the user for the credit card number
    do
    {
        credit_card_number = get_long_long("Enter your credit card number: ");
    }
    while (credit_card_number <= 0);

    // Calculate the sum of digits
    int sum = 0;
    bool is_second_digit = false;

    while (credit_card_number > 0)
    {
        int digit = credit_card_number % 10;

        if (is_second_digit)
        {
            digit *= 2;

            if (digit >= 10)
            {
                digit = digit / 10 + digit % 10;
            }
        }

        sum += digit;
        is_second_digit = !is_second_digit;
        credit_card_number /= 10;
    }

    // Check if the card is valid
    if (sum % 10 == 0)
    {
        // Determine the card type
        int card_length = 0;
        long long temp = credit_card_number;

        while (temp > 0)
        {
            temp /= 10;
            card_length++;
        }

        int first_digit = credit_card_number / 10^(card_length - 1);

        if ((card_length == 15) && (first_digit == 3))
        {
            printf("AMEX\n");
        }
        else if ((card_length == 16) && (first_digit == 5))
        {
            printf("MASTERCARD\n");
        }
        else if ((card_length == 13 || card_length == 16) && (first_digit == 4))
        {
            printf("VISA\n");
        }
        else
        {
            printf("INVALID\n");
        }
    }
    else
    {
        printf("INVALID\n");
    }

    return 0;
}
