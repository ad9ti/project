#	Write a program to check whether all the values in a dictionary are same or not using lambda function.
samevalues = lambda d: len(set(d.values())) == 1

dict1 = {'a': 5, 'b': 5, 'c': 5}
dict2 = {'x': 10, 'y': 20, 'z': 10}

print(samevalues(dict1))
print(samevalues(dict2))