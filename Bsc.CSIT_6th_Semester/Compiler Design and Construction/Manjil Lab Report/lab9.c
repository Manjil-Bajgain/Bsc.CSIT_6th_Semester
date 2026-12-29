#include <stdio.h>
#include <string.h>

int main()
{
    int count;
    char dest[20], first[20], second[20], oper[5];

    printf("Enter number of TAC instructions: ");
    scanf("%d", &count);

    printf("\nEnter TAC instructions:\n");

    printf("\nGenerated Machine Code:\n");

    for (int i = 0; i < count; i++)
    {
        scanf("%s = %s %s %s", dest, first, oper, second);

        printf("LOAD R0, %s\n", first);

        if (strcmp(oper, "+") == 0)
        {
            printf("ADD R0, %s\n", second);
        }
        else if (strcmp(oper, "-") == 0)
        {
            printf("SUB R0, %s\n", second);
        }
        else if (strcmp(oper, "*") == 0)
        {
            printf("MUL R0, %s\n", second);
        }
        else if (strcmp(oper, "/") == 0)
        {
            printf("DIV R0, %s\n", second);
        }

        printf("STORE %s, R0\n\n", dest);
    }

    return 0;
}