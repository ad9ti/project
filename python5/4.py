'''Create a dictionary of n persons where key is name and value is city.

a) Display all names

b) Display all city names

c) Display student name and city of all students.

d) Count number of students in each city.'''

persons = {
    "Aditi": "WB",
    "Siya": "Bhopal",
    "Anand": "Bihar",
    "Tata": "Banglore",
    "Farhan": "MP",
    "Tushar" : "Delhi",
    "Kabir" : "Hyd"
}

print("all names")
print(persons.keys())

print("cities")
print(persons.values())

print("\nStudent names and cities:")
for key,value in persons.items():
    print(f"name:{key}, city:{value}")

city = set(persons.values())
count = 0

for i in city:
    for j in persons.values():
        if i == j:
            count+=1
    print(i,count)
    count= 0
