%{
#include <stdio.h>
#include <stdlib.h>

int value[26];
int known[26] = {0};
%}

%%

[a-zA-Z]=[0-9]+[/+*-][0-9]+ {
    char var, op;
    int a, b, result;

    sscanf(yytext, "%c=%d%c%d", &var, &a, &op, &b);

    switch(op)
    {
        case '+':
            result = a + b;
            break;

        case '-':
            result = a - b;
            break;

        case '*':
            result = a * b;
            break;

        case '/':
            result = a / b;
            break;
    }

    value[var - 'a'] = result;
    known[var - 'a'] = 1;

    printf("%c = %d <-- Constant Folding\n", var, result);
}

[a-zA-Z]=[a-zA-Z][/+*-][0-9]+ {
    char var, opvar, op;
    int b, result;

    sscanf(yytext, "%c=%c%c%d", &var, &opvar, &op, &b);

    if(known[opvar - 'a'])
    {
        switch(op)
        {
            case '+':
                result = value[opvar - 'a'] + b;
                break;

            case '-':
                result = value[opvar - 'a'] - b;
                break;

            case '*':
                result = value[opvar - 'a'] * b;
                break;

            case '/':
                result = value[opvar - 'a'] / b;
                break;
        }

        value[var - 'a'] = result;
        known[var - 'a'] = 1;

        printf("%c = %d <-- Constant Propagation\n", var, result);
    }
}

. ;

%%

int main()
{
    printf("Enter intermediate code:\n");
    yylex();

    return 0;
}

int yywrap()
{
    return 1;
}