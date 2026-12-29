%{
#include <stdio.h>
#include <stdlib.h>

int num1 = 0, num2 = 0;
char op;
%}

%%

[0-9]+    {
    if (num1 == 0)
        num1 = atoi(yytext);
    else
        num2 = atoi(yytext);
}

[+\-*/]    {
    op = yytext[0];
}

\n    {
    switch (op)
    {
        case '+':
            printf("Result = %d\n", num1 + num2);
            break;

        case '-':
            printf("Result = %d\n", num1 - num2);
            break;

        case '*':
            printf("Result = %d\n", num1 * num2);
            break;

        case '/':
            if (num2 != 0)
                printf("Result = %d\n", num1 / num2);
            else
                printf("Cannot divide by zero\n");
            break;
    }

    return 0;
}

[ \t]    ;

.    {
    printf("Invalid input\n");
}

%%

int yywrap()
{
    return 1;
}

int main()
{
    printf("Enter calculation: ");
    yylex();
    return 0;
} 
