#Write a Python function to print 1 to n using recursion. (Note: Do not use loop)
def print_numbers(n):
    if n <= 0:
        return
    print(n)
    print_numbers(n - 1)

print_numbers(5)