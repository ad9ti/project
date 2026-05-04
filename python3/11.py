def sum_series(n):
    i = 1
    total = 0
    while i <= n:
        total += 1 / i
        i += 1
    return total


n = int(input("Enter the value of n: "))

result = sum_series(n)
print("Sum of the series:", result)