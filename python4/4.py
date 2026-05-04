"""WAP to enter a string and a substring. You have to print the number of times that the substring occurs in the given string. String traversal will take place from left to right, not from right to left.
Sample Input
ABCDCDC
CDC
Sample Output
2"""
string = input('Enter a string: ')
sub = input('Enter sub string: ')

count = 0
i = 0

while i <= len(string) - len(sub):
    if string[i:i + len(sub)] == sub:
        count += 1
    i += 1

print(count)

