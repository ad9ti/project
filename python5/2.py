#Create a tuple to store n numeric values and find average of all values.
n = int(input("Enter number of values: "))

numbers = ()  

for i in range(n):
    num = float(input(f"Enter value {i+1}: "))
    numbers = numbers + (num,)   

average = sum(numbers) / n

print("Tuple:", numbers)
print("Average:", average)