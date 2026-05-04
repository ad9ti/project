#Count and print all numbers divisible by 5 or 7 between 1 to 100.
num = 1
count = 0

print("Numbers divisible by 5 or 7 between 1 and 100:")

while num <= 100:
    if num % 5 == 0 or num % 7 == 0:
        print(num, end=" ")
        count += 1
    num += 1

print("Total count =", count)