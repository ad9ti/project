#Write a Python function to find the maximum and minimum numbers from a sequence of numbers.  (Note: Do not use built-in functions.)
def findmax(numbers):
    maximum = numbers[0]

    for num in numbers:
        if num > maximum:
            maximum = num

    return maximum

def findmin(numbers):
    minimum = numbers[0]

    for num in numbers:
        if num < minimum:
            minimum = num

    return minimum

num = [12, 45, 7, 23, 89, 34]
maxv = findmax(num)
minv = findmin(num)

print("Maximum:", maxv)
print("Minimum:", minv)