#Write a program to print sum of digits.
def sum_of_digits(n):
    total = 0
    temp = n
    while temp > 0:
        digit = temp % 10
        total += digit
        temp //= 10
    return total


num = int(input("Enter a number: "))
print("Sum of digits =", sum_of_digits(num))

