#include <stdio.h>
#include <string.h>
#include <ctype.h>
#include <stdlib.h>
#include <math.h>

char stack[100][20];
int top = -1;

int precedence(char op)
{
    if (op == '+' || op == '-')
        return 1;

    if (op == '*' || op == '/')
        return 2;

    if (op == '^')
        return 3;

    return 0;
}

void push(char str[])
{
    strcpy(stack[++top], str);
}

char *pop()
{
    return stack[top--];
}

void reverse(char str[])
{
    int i, j;
    char temp;

    for (i = 0, j = strlen(str) - 1; i < j; i++, j--)
    {
        temp = str[i];
        str[i] = str[j];
        str[j] = temp;
    }
}

void infixToPrefix(char infix[], char prefix[])
{
    char reversed[200];
    char postfix[200];
    char opStack[100];
    int opTop = -1;
    int i, j = 0;

    strcpy(reversed, infix);
    reverse(reversed);

    for (i = 0; reversed[i] != '\0'; i++)
    {
        if (reversed[i] == '(')
            reversed[i] = ')';

        else if (reversed[i] == ')')
            reversed[i] = '(';
    }

    for (i = 0; reversed[i] != '\0'; i++)
    {
        char ch = reversed[i];

        if (isalnum(ch))
        {
            postfix[j++] = ch;
        }
        else if (ch == '(')
        {
            opStack[++opTop] = ch;
        }
        else if (ch == ')')
        {
            while (opTop >= 0 && opStack[opTop] != '(')
                postfix[j++] = opStack[opTop--];

            opTop--;
        }
        else
        {
            while (opTop >= 0 &&
                   opStack[opTop] != '(' &&
                   precedence(opStack[opTop]) > precedence(ch))
            {
                postfix[j++] = opStack[opTop--];
            }

            opStack[++opTop] = ch;
        }
    }

    while (opTop >= 0)
        postfix[j++] = opStack[opTop--];

    postfix[j] = '\0';

    strcpy(prefix, postfix);
    reverse(prefix);
}

int calculate(int a, int b, char op)
{
    switch (op)
    {
        case '+': return a + b;
        case '-': return a - b;
        case '*': return a * b;
        case '/': return a / b;
        case '^': return (int)pow(a, b);
    }

    return 0;
}

int evaluatePrefix(char prefix[])
{
    int values[100];
    int vTop = -1;

    for (int i = strlen(prefix) - 1; i >= 0; i--)
    {
        if (isdigit(prefix[i]))
        {
            values[++vTop] = prefix[i] - '0';
        }
        else
        {
            int a = values[vTop--];
            int b = values[vTop--];

            values[++vTop] = calculate(a, b, prefix[i]);
        }
    }

    return values[vTop];
}

int main()
{
    char infix[100];
    char prefix[100];

    printf("Enter infix expression: ");
    scanf("%s", infix);

    infixToPrefix(infix, prefix);

    printf("\nPrefix Expression: %s", prefix);
    printf("\nEvaluation Result: %d\n", evaluatePrefix(prefix));

    return 0;
}