# Write a program to count and display the number of capital letters in a given string.
text = input("Enter a string: ")

count = 0
i = 0

while i < len(text):
    if text[i].isupper():
        count += 1
    i += 1

print("Number of capital letters:", count)
