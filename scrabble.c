#include <stdio.h>
#include <ctype.h>

// Function to calculate the score for a given letter
int getLetterScore(char letter) {
    // Implement scoring rules for each letter
    // For example:
    // A, E, I, O, U, L, N, R, S, T: 1 point
    // D, G: 2 points
    // B, C, M, P: 3 points
    // F, H, V, W, Y: 4 points
    // K: 5 points
    // J, X: 8 points
    // Q, Z: 10 points
}

// Function to calculate the score for a given word
int getWordScore(const char* word) {
    int score = 0;
    while (*word) {
        score += getLetterScore(toupper(*word));
        word++;
    }
    return score;
}

int main() {
    char word[100];
    printf("Enter a word: ");
    scanf("%s", word);

    int score = getWordScore(word);
    printf("Score for '%s' is: %d\n", word, score);

    return 0;
}
