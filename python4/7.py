'''Create 2 sets s1 and s2 of n fruits each by taking input from user and find:
a)	Fruits which are in both sets s1 and s2
b)	Fruits only in s1 but not in s2
c)	Count of all fruits from s1 and s2
8.	Take two sets and apply various set operations on them :
S1 = {Red ,yellow, orange , blue }
S2 = {violet, blue , purple}'''

n1 = int(input("Enter number of fruits for set 1: "))
s1 = set()
print("Enter fruits for set 1:")
i = 0
while i < n1:
    fruit = input().strip()
    s1.add(fruit)
    i += 1

n2 = int(input("Enter number of fruits for set 2: "))
s2 = set()
print("Enter fruits for set 2:")
i = 0
while i < n2:
    fruit = input().strip()
    s2.add(fruit)
    i += 1

both = s1 & s2
print("Fruits in both sets:", both)

only_s1 = s1 - s2
print("Fruits only in s1:", only_s1)

all_fruits = s1 | s2
print("Total number of unique fruits in both sets:", len(all_fruits))
