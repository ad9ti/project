#Write a recursive function to print Fibonacci series upto n terms.
def fibonacci(n):
    if n == 1:
        return 0
    elif n == 2:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

def print_fibonacci(n, current=1):
    if current > n:
        return
    print(fibonacci(current), end=" ")
    print_fibonacci(n, current + 1)

print_fibonacci(7)