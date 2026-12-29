%{
#include <stdio.h>
int count = 0;
%}

%%

"int"|"float"|"char"|"double"|"if"|"else"|"for"|"while"|"return"|"void"    {
    printf("Keyword found: %s\n", yytext);
    count++;
}

[a-zA-Z]+    { }
[ \t]+       { }
\n           { return 0; }
.            { }

%%

int yywrap()
{
    return 1;
}

int main()
{
    printf("Enter a string: ");
    yylex();
    printf("Number of keywords = %d\n", count);
    return 0;
}