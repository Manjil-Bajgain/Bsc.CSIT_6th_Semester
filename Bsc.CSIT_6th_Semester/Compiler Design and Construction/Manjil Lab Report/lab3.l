%{
#include <stdio.h>
#include <string.h>

int isPalindrome(char str[])
{
    int i = 0;
    int j = strlen(str) - 1;

    while (i < j)
    {
        if (str[i] != str[j])
            return 0;

        i++;
        j--;
    }

    return 1;
}
%}

%%

[0-9]+      {
                if (isPalindrome(yytext))
                    printf("%s is a palindrome.\n", yytext);
                else
                    printf("%s is not a palindrome.\n", yytext);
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
    printf("Enter a digit: ");
    yylex();

    return 0;
}