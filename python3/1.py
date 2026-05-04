#1.	Find a factorial of given number.
def factorial(n):
    fact = 1
    i = 1
    while i <= n:
        fact *= i
        i += 1
    return fact

num = int(input("Enter a number: "))

if num < 0:
    print("negative number")
else:
    print("Factorial =", factorial(num))