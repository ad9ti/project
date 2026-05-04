#Print Fibonacci series up to given term.
n = int(input("Enter number of terms: "))

a = 0
b = 1

if n <= 0:
    print("Invalid input")
elif n == 1:
    print(a)
else:
    print(a, b, end=" ")
    i = 3
    while i <= n:
        c = a + b
        print(c, end=" ")
        a = b
        b = c
        i += 1