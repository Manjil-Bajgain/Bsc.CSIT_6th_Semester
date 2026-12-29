#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <ctype.h>

#define MAX 20

char lhs[MAX][20];
char rhs[MAX][50];

char variables[MAX][20];
int values[MAX];
int count = 0;

int isNumber(char str[]) {
    int i = 0;

    if (str[0] == '-' || str[0] == '+')
        i++;

    if (str[i] == '\0')
        return 0;

    for (; str[i] != '\0'; i++) {
        if (!isdigit(str[i]))
            return 0;
    }

    return 1;
}

int getValue(char var[], int *value) {
    int i;

    for (i = 0; i < count; i++) {
        if (strcmp(variables[i], var) == 0) {
            *value = values[i];
            return 1;
        }
    }

    return 0;
}

void storeValue(char var[], int value) {
    int i;

    for (i = 0; i < count; i++) {
        if (strcmp(variables[i], var) == 0) {
            values[i] = value;
            return;
        }
    }

    strcpy(variables[count], var);
    values[count] = value;
    count++;
}

int calculate(int a, int b, char op) {
    switch (op) {
        case '+': return a + b;
        case '-': return a - b;
        case '*': return a * b;
        case '/': return a / b;
    }

    return 0;
}

int main() {
    int n, i;
    char line[100];
    char op1[20], op2[20];
    char operation;
    int value1, value2;

    printf("Enter number of intermediate code statements: ");
    scanf("%d", &n);
    getchar();

    printf("Enter intermediate code:\n");

    for (i = 0; i < n; i++) {
        fgets(line, sizeof(line), stdin);

        line[strcspn(line, "\n")] = '\0';

        sscanf(line, "%s = %[^\n]", lhs[i], rhs[i]);
    }

    printf("\nOriginal Intermediate Code:\n");

    for (i = 0; i < n; i++) {
        printf("%s = %s\n", lhs[i], rhs[i]);
    }

    printf("\nOptimized Intermediate Code:\n");

    for (i = 0; i < n; i++) {

        /* Case 1: Direct constant assignment */
        if (isNumber(rhs[i])) {
            value1 = atoi(rhs[i]);

            storeValue(lhs[i], value1);

            printf("%s = %d\n", lhs[i], value1);
        }

        /* Case 2: Expression with two operands */
        else if (sscanf(rhs[i], "%s %c %s",
                        op1, &operation, op2) == 3) {

            /* Constant Propagation */
            if (!isNumber(op1) && getValue(op1, &value1))
                sprintf(op1, "%d", value1);

            if (!isNumber(op2) && getValue(op2, &value2))
                sprintf(op2, "%d", value2);

            /* Constant Folding */
            if (isNumber(op1) && isNumber(op2)) {

                value1 = atoi(op1);
                value2 = atoi(op2);

                int result = calculate(value1, value2, operation);

                storeValue(lhs[i], result);

                printf("%s = %d\n", lhs[i], result);
            }
            else {
                printf("%s = %s %c %s\n",
                       lhs[i], op1, operation, op2);
            }
        }

        /* Case 3: Variable assignment */
        else if (getValue(rhs[i], &value1)) {

            /* Constant Propagation */
            storeValue(lhs[i], value1);

            printf("%s = %d\n", lhs[i], value1);
        }

        else {
            printf("%s = %s\n", lhs[i], rhs[i]);
        }
    }

    return 0;
}