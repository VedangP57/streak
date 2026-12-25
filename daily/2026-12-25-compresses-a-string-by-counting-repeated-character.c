/*
Compresses a string by counting repeated characters and prints the result.
*/

#include <stdio.h>
#include <string.h>

void compressString() {
    const char *input = "aaabbbcccaaa";
    int length = strlen(input);
    int count = 1;

    for (int i = 1; i <= length; i++) {
        if (i < length && input[i] == input[i - 1]) {
            count++;
        } else {
            printf("%c%d", input[i - 1], count);
            count = 1;
        }
    }
}

int main() {
    compressString();
    return 0;
}
