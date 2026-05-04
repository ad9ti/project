''' 1.Create a class of student (name, sap id, marks[phy,chem,maths] ).
 Create 3 objects by taking inputs from the user and display details of all students.'''
class Student:
    def __init__(self, name, sap, marks):
        self.name = name
        self.sap = sap
        # print('hello')
        self.marks = marks  

    def display(self):
        print(f"Name    : {self.name}")
        print(f"SAP ID  : {self.sap}")
        print(f"Physics : {self.marks[0]}")
        print(f"Chemistry: {self.marks[1]}")
        print(f"Maths   : {self.marks[2]}")
        avg = sum(self.marks)/len(self.marks)
        print(f"Average : {avg}")

students = []

for i in range(1, 4):
    name   = input("Name: ")
    sap_id = input("SAP ID: ")
    phy    = float(input("Physics marks: "))
    chem   = float(input("Chemistry marks: "))
    maths  = float(input("Maths marks: "))
    students.append(Student(name, sap_id, [phy, chem, maths]))

print("Student Details")
for s in students:
    s.display()
    print()