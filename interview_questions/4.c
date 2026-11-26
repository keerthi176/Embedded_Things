// find the common elements in an array
// arr[] = {1,2,1,3,3}

#include <stdio.h>

int main(void)
{
    int arr[5] = {1,2,1,3,3};
    int count = 0;

    for(int i = 0; i<5; i++)
    {
        for(int j = i+1; j<5; j++)
        {
            if(arr[i] == arr[j])
            {
                printf("common element:%d\n", arr[i]);
                count++;
                break;
            }
        }
    }

    if(count == 0)
    {
        printf("no common elements found\n");
    }

    return 0;
}