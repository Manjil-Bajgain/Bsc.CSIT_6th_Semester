#include <stdio.h>
#include <ctype.h>
#include <string.h>

int isKeyword(char word[])
{
    char keywords[][20] = {
        "int", "float", "char", "double",
        "if", "else", "while", "for",
        "return", "void", "main"
    };

    int n = sizeof(keywords) / sizeof(keywords[0]);

    for (int i = 0; i < n; i++)
    {
        if (strcmp(word, keywords[i]) == 0)
            return 1;
    }

    return 0;
}

int main()
{
    char input[500];
    int i = 0;

    printf("Enter source code: ");
    fgets(input, sizeof(input), stdin);

    printf("\nLexical Analysis:\n");

    while (input[i] != '\0')
    {
        /* Ignore whitespace */
        if (isspace(input[i]))
        {
            i++;
            continue;
        }

        /* Identifier or keyword */
        if (isalpha(input[i]) || input[i] == '_')
        {
            char word[50];
            int j = 0;

            while (isalnum(input[i]) || input[i] == '_')
            {
                word[j++] = input[i++];
            }

            word[j] = '\0';

            if (isKeyword(word))
                printf("KEYWORD     : %s\n", word);
            else
                printf("IDENTIFIER   : %s\n", word);
        }

        /* Number */
        else if (isdigit(input[i]))
        {
            char number[50];
            int j = 0;
            int dotCount = 0;

            while (isdigit(input[i]) || input[i] == '.')
            {
                if (input[i] == '.')
                    dotCount++;

                number[j++] = input[i++];
            }

            number[j] = '\0';

            if (dotCount > 1)
                printf("LEXICAL ERROR: Invalid number '%s'\n", number);
            else
                printf("NUMBER       : %s\n", number);
        }

        /* String literal */
        else if (input[i] == '"')
        {
            char str[100];
            int j = 0;

            i++;

            while (input[i] != '"' &&
                   input[i] != '\0' &&
                   input[i] != '\n')
            {
                str[j++] = input[i++];
            }

            str[j] = '\0';

            if (input[i] != '"')
            {
                printf("LEXICAL ERROR: Unterminated string \"%s\n", str);
            }
            else
            {
                printf("STRING       : \"%s\"\n", str);
                i++;
            }
        }

        /* Operators */
        else if (input[i] == '+' || input[i] == '-' ||
                 input[i] == '*' || input[i] == '/' ||
                 input[i] == '=' || input[i] == '<' ||
                 input[i] == '>' || input[i] == '!')
        {
            char op[3];

            op[0] = input[i];
            op[1] = '\0';

            if ((input[i] == '=' || input[i] == '<' ||
                 input[i] == '>' || input[i] == '!') &&
                input[i + 1] == '=')
            {
                op[1] = '=';
                op[2] = '\0';
                i++;
            }

            printf("OPERATOR     : %s\n", op);
            i++;
        }

        /* Delimiters */
        else if (input[i] == ';' || input[i] == ',' ||
                 input[i] == '(' || input[i] == ')' ||
                 input[i] == '{' || input[i] == '}' ||
                 input[i] == '[' || input[i] == ']')
        {
            printf("DELIMITER    : %c\n", input[i]);
            i++;
        }

        /* Anything else is a lexical error */
        else
        {
            printf("LEXICAL ERROR: Invalid symbol '%c'\n",
                   input[i]);
            i++;
        }
    }

    return 0;
}