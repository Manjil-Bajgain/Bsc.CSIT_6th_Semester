%{
#include <stdio.h>

int count = 0;
int invalid = 0;
%}

%%

"("         { count++; }

")"         {
                if (count > 0)
                    count--;
                else
                    invalid = 1;
            }

\n          { return 0; }

.           ;

%%

int yywrap()
{
    return 1;
}

int main()
{
    printf("Enter an arithmetic expression: ");
    yylex();

    if (count == 0 && invalid == 0)
        printf("Parentheses are balanced.\n");
    else
        printf("Parentheses are not balanced.\n");

    return 0;
}