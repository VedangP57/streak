# Finds and prints all Armstrong numbers below 1000

for num in range(1, 1000):
    order = len(str(num))
    sum_of_digits = sum(int(digit) ** order for digit in str(num))
    if num == sum_of_digits:
        print(num)
