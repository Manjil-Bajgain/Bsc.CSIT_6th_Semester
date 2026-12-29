%{
#include <stdio.h>

int whitespace = 0;
%}

%%

[ \t\n]      { whitespace++; }

.             ;

%%

int yywrap()
{
    return 1;
}

int main()
{
    printf("Enter a string: ");
    yylex();

    printf("\nNumber of white-space characters = %d\n", whitespace);

    return 0;
}