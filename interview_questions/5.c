//  write a C program to find the palindrome or not using pointer.

#include"stdio.h"

int main(void)
{
    char str_arr[15] = "madam";
    char *ptr1 = str_arr;
    char *ptr2 = str_arr;

    // move ptr2 to the end of the string
    while(*ptr2 != '\0')
    {
        ptr2++;
    }
    ptr2--; // move back to the last character

    int is_palindrome = 1; // assume it is a palindrome

    while(ptr1 < ptr2)
    {
        if(*ptr1 != *ptr2)
        {
            is_palindrome = 0; // not a palindrome
            break;
        }
        ptr1++;
        ptr2--;
    }

    if(is_palindrome)
    {
        printf("The string is a palindrome.\n");
    }
    else
    {
        printf("The string is not a palindrome.\n");
    }

    return 0;
}