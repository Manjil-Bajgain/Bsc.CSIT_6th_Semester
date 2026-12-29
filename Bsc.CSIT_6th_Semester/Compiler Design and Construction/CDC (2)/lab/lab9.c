#include <stdio.h>
#include <string.h>

int main()
{
    int n;
    char result[20], arg1[20], op[5], arg2[20];

    printf("Enter number of three-address instructions: ");
    scanf("%d", &n);

    printf("\nEnter TAC instructions:\n");

    printf("\nSimplified Machine Code:\n");

    for (int i = 0; i < n; i++)
    {
        scanf("%s = %s %s %s", result, arg1, op, arg2);

        printf("LOAD R0, %s\n", arg1);

        if (strcmp(op, "+") == 0)
            printf("ADD R0, %s\n", arg2);

        else if (strcmp(op, "-") == 0)
            printf("SUB R0, %s\n", arg2);

        else if (strcmp(op, "*") == 0)
            printf("MUL R0, %s\n", arg2);

        else if (strcmp(op, "/") == 0)
            printf("DIV R0, %s\n", arg2);

        printf("STORE %s, R0\n\n", result);
    }

    return 0;
}