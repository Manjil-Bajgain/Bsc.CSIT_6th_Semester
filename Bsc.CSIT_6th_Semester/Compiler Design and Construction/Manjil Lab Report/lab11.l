%{
#include <stdio.h>
%}

%%

[0-9]+ {
    printf("NUMBER      : %s\n", yytext);
}

[a-zA-Z][a-zA-Z0-9]* {
    printf("IDENTIFIER  : %s\n", yytext);
}

[+\-*/=] {
    printf("OPERATOR    : %s\n", yytext);
}

[()] {
    printf("PARENTHESIS : %s\n", yytext);
}

[ \t\n]+ ;

%%

int yywrap()
{
    return 1;
}

int main()
{
    printf("Enter input string:\n");
    yylex();

    return 0;
}