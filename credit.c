#include <stdio.h>
#include <stdbool.h>

bool is_valid_credit_card(long long number) {
    // Convert the credit card number to a string for easier manipulation
    char num_str[20]; // Assuming the credit card number will not exceed 19 digits
    sprintf(num_str, "%lld", number);

    // Check if the number is the correct length for a credit card
    int len = 0;
    for (int i = 0; num_str[i] != '\0'; i++) {
        len++;
    }
    if (!(len >= 13 && len <= 16)) {
        return false;
    }

    // Use Luhn's algorithm to validate the credit card number
    int total = 0;
    for (int i = len - 2; i >= 0; i -= 2) {
        int num = (num_str[i] - '0') * 2;
        if (num > 9) {
            num = num % 10 + num / 10;
        }
        total += num;
    }

    for (int i = len - 1; i >= 0; i -= 2) {
        total += num_str[i] - '0';
    }

    return total % 10 == 0;
}

const char* get_credit_card_network(long long number) {
    char num_str[20];
    sprintf(num_str, "%lld", number);

    if (num_str[0] == '4') {
        return "Visa";
    } else if (num_str[0] == '5' && num_str[1] >= '1' && num_str[1] <= '5') {
        return "MasterCard";
    } else if ((num_str[0] == '3' && num_str[1] == '4') || (num_str[0] == '3' && num_str[1] == '7')) {
        return "American Express";
    } else if (num_str[0] == '6' && num_str[1] == '0' && num_str[2] == '1' && num_str[3] == '1') {
        return "Discover";
    } else {
        return "Unknown";
    }
}

int main() {
    long long credit_card_number;
    printf("Enter your credit card number: ");
    scanf("%lld", &credit_card_number);

    if (is_valid_credit_card(credit_card_number)) {
        const char* network = get_credit_card_network(credit_card_number);
        printf("Card network: %s\n", network);
    } else {
        printf("Invalid credit card number.\n");
    }

    return 0;
}
