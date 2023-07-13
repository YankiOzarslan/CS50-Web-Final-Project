#include <stdio.h>
#include <cs50.h>

int main(void)
{
    // Prompt the user for the starting population size
    int startSize;
    do
    {
        startSize = get_int("Start size: ");
    }
    while (startSize < 9);

    // Prompt the user for the ending population size
    int endSize;
    do
    {
        endSize = get_int("End size: ");
    }
    while (endSize < startSize);

    // Calculate the number of years required for the population to reach the target size
    int years = 0;
    int population = startSize;

    while (population < endSize)
    {
        population = population + (population / 3) - (population / 4);
        years++;
    }

    // Print the number of years
    printf("Years: %i\n", years);

    return 0;
}


