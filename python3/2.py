#2.	Find whether the given number is Armstrong number.
n = int(input("Enter a number: "))
temp = n
count = 0
sum = 0


while temp > 0:
    count += 1
    temp //= 10

temp = n


while temp > 0:
    digit = temp % 10
    sum += digit ** count
    temp //= 10

if sum == n:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
