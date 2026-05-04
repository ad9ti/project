'''2.	Store integers in a file.
a.	Find the max number
b.	Find average of all numbers
c.	Count number of numbers greater than 100'''

with open("numbers.txt", "w") as f:
    n = int(input("no. of numbers to be added: "))
    for i in range(n):
        num = int(input("Enter number: "))
        f.write(str(num) + "\n")

with open("numbers.txt", "r") as f:
    numbers = []
    for line in f:
        line = line.strip()      
        if line:             
            numbers.append(int(line)) 

max_num = max(numbers)
print("Maximum number:", max_num)

avg = sum(numbers) / len(numbers)
print("Average:", avg)

count = 0
for n in numbers:
    if n > 100:
        count = count + 1
print("Numbers > 100:", count)