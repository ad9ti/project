#Write a Python function that takes a positive integer and returns the sum of the cube of all the positive integers smaller than the specified number. 
def sumOfCubes(n):
    if n <= 0:
        return 0

    total = 0
    for i in range(1, n):
        total = total + (i ** 3)
    
    return total

number = 5
result = sumOfCubes(number)
print("Sum of cubes:", result)