/*
Prints the prime factorization of the numbers 2 to 40.
*/

#include <stdio.h>

void primeFactorization(int num) {
    int originalNum = num;
    printf("%d: ", originalNum);
    for (int factor = 2; factor * factor <= num; factor++) {
        while (num % factor == 0) {
            printf("%d", factor);
            num /= factor;
            if (num != 1) printf(" * ");
        }
    }
    if (num != 1) printf("%d", num);
    printf("\n");
}

int main() {
    for (int i = 2; i <= 40; i++) {
        primeFactorization(i);
    }
    return 0;
}
