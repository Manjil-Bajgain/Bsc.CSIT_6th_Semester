%{
#include <stdio.h>

int count = 0;
%}

%%

[ \t] {
    count++;
}

\n {
    printf("Number of white spaces = %d\n", count);
    return 0;
}

. ;

%%

int yywrap()
{
    return 1;
}

int main()
{
    printf("Enter a text:\n");
    yylex();

    return 0;
}