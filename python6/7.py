'''	Write functions to explain mentioned concepts:
a.	Keyword argument
b.	Default argument
c.	Variable length argument
'''
#Keyword argument
def greet(name, age):
    print(f"Hello {name}, you are {age} years old.")

greet(age=25, name="Alice")

#Default argument
def greet(name, age=18):
    print(f"Hello {name}, you are {age} years old.")
greet("Bob")         
greet("Charlie", 30) 

#Variable length argument
def add_numbers(*numbers):
    total = 0
    for num in numbers:
        total += num
    print("Sum:", total)

add_numbers(1, 2, 3)
add_numbers(5, 10, 15, 20)