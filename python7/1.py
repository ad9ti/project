'''1.	Add few names, one name in each row, in “name.txt file”.
a.	Count no of names
b.	Count all names starting with vowel
c.	Find longest name'''

with open("name.txt", "w") as f:
    n = int(input("number of names: "))
    for i in range(n):
        name = input("Enter name: ")
        f.write(name + "\n")

with open("name.txt", "r") as f:
    names = f.read().splitlines()

total_names = len(names)
print("Total number of names:", total_names)

vowels = "aeiouAEIOU"
vsum = 0
for n in names:
    if n and n[0] in vowels:
        vsum += 1
print("Names starting with a vowel:", vsum)

l= ""
for n in names:
    if len(n) > len(l):
        l = n

print("Longest name:", l)