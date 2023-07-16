#include <stdio.h>

int main() {
    int height;

    // Get user input for the height of the half-pyramid
    do {
        printf("Enter the height of the half-pyramid (1 to 8): ");
        scanf("%d", &height);
    } while (height < 1 || height > 8);

    // Print the half-pyramid row by row
    for (int i = 1; i <= height; i++) {
        // Print spaces for alignment
        for (int j = 0; j < height - i; j++) {
            printf(" ");
        }

        // Print the bricks (#)
        for (int j = 0; j < i; j++) {
            printf("#");
        }

        // Move to the next line after each row
        printf("\n");
    }

    return 0;
}
