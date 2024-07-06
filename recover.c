#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

int main(int argc, char *argv[])
{
if(argc != 2)
{
    printf("Usage: ./recover FILE\n");
        return 1;
        }
    FILE *card = fopen(argv[1], "r");
    if(card==NULL)
    {
        printf("Could not open %s.\n",argv[1]);
        return 2;
    }
     FILE*card=NULL;
      BYTE buffer[512];


    uint8_t buffer[512];
    while (fread(buffer, 1, 512, card) == 512)
    {
        if(buffer[0]==0xFF&&buffer[1]==0xD8&&buffer[2]==0xFF&&(buffer[3]&0xF0)==0xE0)
        {
            if(card != NULL)
            {
                 fclose(card);
            }
            sprintf(filename, "%03d.jpg", jpeg++);
            card = fopen(filename, "w");
        }
        if(card !=NULL)
        {
 fwrite(buffer, sizeof(BYTE)*512, 1, card);
        }
        }
        if (card != NULL)
     {
      fclose(card);
     }

    //close input file (forensic image)
      fclose(inptr);

    return 0;

}
