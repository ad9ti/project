#Write a program to create a counter to show that how many times the program is executed.
filename = "counter.txt"

try:
    with open(filename, "r") as f:
        count = int(f.read())
except FileNotFoundError:
    count = 0 
except ValueError:
    count = 0  
count += 1

with open(filename, "w") as f:
    f.write(str(count))


print(f"This program has been executed {count} times.")