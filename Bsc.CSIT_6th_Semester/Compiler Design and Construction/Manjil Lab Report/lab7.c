#include <stdio.h>
#include <string.h>
#include <ctype.h>

char stack[100];
int top = -1;
int tempCount = 1;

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

void push(char ch)
{
    stack[++top] = ch;
}

char pop()
{
    return stack[top--];
}

char peek()
{
    if (top == -1)
        return '\0';
    return stack[top];
}

void infixToPostfix(char infix[], char postfix[])
{
    int i, j = 0;
    char ch;

    for (i = 0; infix[i] != '\0'; i++)
    {
        ch = infix[i];

        if (isalnum(ch))
        {
            postfix[j++] = ch;
        }
        else if (ch == '(')
        {
            push(ch);
        }
        else if (ch == ')')
        {
            while (top != -1 && peek() != '(')
                postfix[j++] = pop();

            pop();
        }
        else
        {
            while (top != -1 &&
                   peek() != '(' &&
                   precedence(peek()) >= precedence(ch))
            {
                postfix[j++] = pop();
            }

            push(ch);
        }
    }

    while (top != -1)
        postfix[j++] = pop();

    postfix[j] = '\0';
}

void generateTAC(char postfix[])
{
    char operandStack[100][10];
    int opTop = -1;
    char left[10], right[10], temp[10];

    for (int i = 0; postfix[i] != '\0'; i++)
    {
        if (isalnum(postfix[i]))
        {
            operandStack[++opTop][0] = postfix[i];
            operandStack[opTop][1] = '\0';
        }
        else
        {
            strcpy(right, operandStack[opTop--]);
            strcpy(left, operandStack[opTop--]);

            sprintf(temp, "t%d", tempCount++);

            printf("%s = %s %c %s\n",
                   temp, left, postfix[i], right);

            strcpy(operandStack[++opTop], temp);
        }
    }

    printf("Result = %s\n", operandStack[opTop]);
}

int main()
{
    char infix[100], postfix[100];

    printf("Enter arithmetic expression: ");
    scanf("%s", infix);

    infixToPostfix(infix, postfix);

    printf("\nThree Address Code:\n");
    generateTAC(postfix);

    return 0;
}