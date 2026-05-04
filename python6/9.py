#	Write a program to create two lists and generate a dictionary with keys from list1 and values from list2.
list1 = ['a', 'b', 'c', 'd']
list2 = [10, 20, 30, 40]
my= {}
for i in range(len(list1)):
    my[list1[i]] = list2[i]

print(my)