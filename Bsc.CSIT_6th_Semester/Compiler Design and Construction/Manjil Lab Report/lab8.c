#include <stdio.h>
#include <string.h>
#include <ctype.h>
#include <stdlib.h>

#define MAX 100

char opStack[MAX];
int top = -1;

char postfix[MAX][20];
int postfixCount = 0;

char quadruple[MAX][4][20];
char triple[MAX][3][20];

int quadCount = 0;
int tripleCount = 0;

/* Function to determine operator precedence */
int precedence(char op)
{
    switch (op)
    {
        case '^':
            return 3;

        case '*':
        case '/':
            return 2;

        case '+':
        case '-':
            return 1;

        default:
            return 0;
    }
}

/* Push operator onto stack */
void pushOp(char op)
{
    opStack[++top] = op;
}

/* Pop operator from stack */
char popOp()
{
    return opStack[top--];
}

/* Convert infix expression to postfix */
void infixToPostfix(char expression[])
{
    int i = 0;

    while (expression[i] != '\0')
    {
        /* Operand */
        if (isalnum(expression[i]))
        {
            char operand[20];
            int j = 0;

            while (isalnum(expression[i]))
            {
                operand[j++] = expression[i++];
            }

            operand[j] = '\0';

            strcpy(postfix[postfixCount++], operand);
            continue;
        }

        /* Left parenthesis */
        if (expression[i] == '(')
        {
            pushOp(expression[i]);
        }

        /* Right parenthesis */
        else if (expression[i] == ')')
        {
            while (top != -1 && opStack[top] != '(')
            {
                postfix[postfixCount][0] = popOp();
                postfix[postfixCount][1] = '\0';
                postfixCount++;
            }

            if (top != -1)
                popOp();
        }

        /* Operator */
        else if (expression[i] == '+' ||
                 expression[i] == '-' ||
                 expression[i] == '*' ||
                 expression[i] == '/' ||
                 expression[i] == '^')
        {
            while (top != -1 &&
                   opStack[top] != '(' &&
                   precedence(opStack[top]) >= precedence(expression[i]))
            {
                postfix[postfixCount][0] = popOp();
                postfix[postfixCount][1] = '\0';
                postfixCount++;
            }

            pushOp(expression[i]);
        }

        i++;
    }

    /* Pop remaining operators */
    while (top != -1)
    {
        postfix[postfixCount][0] = popOp();
        postfix[postfixCount][1] = '\0';
        postfixCount++;
    }
}

/*
   Search for an already existing common subexpression.

   Returns the temporary variable if the expression already exists.
   Returns NULL if it is a new expression.
*/
char *findCommonSubexpression(char op, char arg1[], char arg2[])
{
    for (int i = 0; i < quadCount; i++)
    {
        if (quadruple[i][0][0] == op &&
            strcmp(quadruple[i][1], arg1) == 0 &&
            strcmp(quadruple[i][2], arg2) == 0)
        {
            return quadruple[i][3];
        }
    }

    return NULL;
}

/* Generate optimized quadruple and triple representation */
void generateRepresentations()
{
    char stack[MAX][20];
    int stackTop = -1;
    int tempCount = 1;

    for (int i = 0; i < postfixCount; i++)
    {
        /* Operand */
        if (isalnum(postfix[i][0]))
        {
            strcpy(stack[++stackTop], postfix[i]);
        }

        /* Operator */
        else
        {
            char operand1[20];
            char operand2[20];
            char temp[20];

            /* Right operand */
            strcpy(operand2, stack[stackTop--]);

            /* Left operand */
            strcpy(operand1, stack[stackTop--]);

            /*
               Check whether this expression has already
               been calculated.
            */
            char *existingTemp =
                findCommonSubexpression(
                    postfix[i][0],
                    operand1,
                    operand2
                );

            if (existingTemp != NULL)
            {
                /*
                   Common subexpression found.
                   Reuse the existing temporary variable.
                */
                strcpy(stack[++stackTop], existingTemp);
            }
            else
            {
                /* Generate new temporary variable */
                sprintf(temp, "t%d", tempCount++);

                /* Generate Quadruple */
                quadruple[quadCount][0][0] = postfix[i][0];
                quadruple[quadCount][0][1] = '\0';

                strcpy(quadruple[quadCount][1], operand1);
                strcpy(quadruple[quadCount][2], operand2);
                strcpy(quadruple[quadCount][3], temp);

                /* Generate Triple */
                triple[tripleCount][0][0] = postfix[i][0];
                triple[tripleCount][0][1] = '\0';

                /*
                   Convert temporary variable into
                   triple reference.
                */
                if (operand1[0] == 't')
                {
                    sprintf(
                        triple[tripleCount][1],
                        "(%d)",
                        atoi(operand1 + 1) - 1
                    );
                }
                else
                {
                    strcpy(
                        triple[tripleCount][1],
                        operand1
                    );
                }

                if (operand2[0] == 't')
                {
                    sprintf(
                        triple[tripleCount][2],
                        "(%d)",
                        atoi(operand2 + 1) - 1
                    );
                }
                else
                {
                    strcpy(
                        triple[tripleCount][2],
                        operand2
                    );
                }

                quadCount++;
                tripleCount++;

                /* Push newly generated temporary */
                strcpy(stack[++stackTop], temp);
            }
        }
    }
}

int main()
{
    char expression[MAX];

    printf("Enter an arithmetic expression: ");
    scanf("%99s", expression);

    /* Convert infix to postfix */
    infixToPostfix(expression);

    /* Generate optimized representations */
    generateRepresentations();

    /* Display Quadruple */
    printf("\nOptimized Quadruple Representation:\n");

    printf("%-10s %-10s %-10s %-10s %-10s\n",
           "No.", "Operator", "Arg1", "Arg2", "Result");

    for (int i = 0; i < quadCount; i++)
    {
        printf("%-10d %-10s %-10s %-10s %-10s\n",
               i,
               quadruple[i][0],
               quadruple[i][1],
               quadruple[i][2],
               quadruple[i][3]);
    }

    /* Display Triple */
    printf("\nOptimized Triple Representation:\n");

    printf("%-10s %-10s %-10s %-10s\n",
           "No.", "Operator", "Arg1", "Arg2");

    for (int i = 0; i < tripleCount; i++)
    {
        printf("%-10d %-10s %-10s %-10s\n",
               i,
               triple[i][0],
               triple[i][1],
               triple[i][2]);
    }

    return 0;
}