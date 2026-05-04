#Count total number of vowels in a given string
s = input("Enter a string: ")
count = 0
i = 0

while i < len(s):
    if s[i].lower() in "aeiou":
        count += 1
    i += 1

print("Total number of vowels:", count)