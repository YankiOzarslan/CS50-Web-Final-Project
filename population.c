#include <cs50.h>
#include <stdio.h>

int main(void)
{
    // TODO: Prompt for start size
int start,end,years = 0;
 do   // TODO: Prompt for end size
{    // TODO: Calculate number of years until we reach threshold
printf("Enter starting population size (minimum9): ")
scanf("%%d",&start);  // TODO: Print number of years
}
while(start < 9);


do
{
    printf("Enter ending population size (minimum %d):",start);
    scanf("%d",&end)
}
while (end < start);


while (start < end)
{
  start = start + start /3 - start / 4;
  years++;
}


printf("Years: %d\n",years);
return 0;
}