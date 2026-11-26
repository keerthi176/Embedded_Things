// reverse a string or an array of characters without using any library function.

#include"stdio.h"

int main(void)
{
    char str_arr[15] = "Hello_embedded";
    int len = 0;

    // calculate the length of the string
    while(str_arr[len] != '\0')
    {
        len++;
    }

    printf("length of the string:%d\n", len);

    // reverse the string
    for(int i = len-1; i>=0; i--)
    {
        printf("%c", str_arr[i]);
    }

    printf("\n");

    return 0;
}