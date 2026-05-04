#Write a program to find if given number is prime number or not.
n = int(input("Enter a number: "))

if n <= 1:
    print("Not a Prime Number")
else:
    i = 2
    flag = 1
    while i <= n // 2:
        if n % i == 0:
            flag = 0
            break
        i += 1

    if flag == 1:
        print("Prime Number")
    else:
        print("Not a Prime Number")
