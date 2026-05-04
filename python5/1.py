#1. Scan n values in range 0-3 and print the number of times each value has occurred.
n = int(input("Enter the number of values: "))

count = [0, 0, 0, 0]

for i in range(n):
    while True:
        value = int(input(f"Enter value {i+1} (0-3): "))
        if 0 <= value <= 3:
            break
        print("Invalid input")
    
    count[value] += 1

for i in range(4):
    print(f"Value {i} occurred {count[i]} times")
    