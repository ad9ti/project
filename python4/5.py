'''Given a string containing both upper and lower case alphabets. Write a Python program to count the number of occurrences of each alphabet (case insensitive) and display the same.
Sample Input
ABaBCbGc
Sample Output
2A
3B
2C
1G'''
s = input().strip().upper()

i = 0
while i < 26:
    ch = chr(ord('A') + i)
    
    count = 0
    j = 0
    while j < len(s):
        if s[j] == ch:
            count += 1
        j += 1
    
    if count > 0:
        print(str(count) + ch)
    
    i += 1