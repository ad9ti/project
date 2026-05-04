''' Add constructor in the above class to initialize student details of n students and implement following methods:
a)	Display() student details
b)	Find Marks_percentage() of each student
c)	 Display result() [Note: if marks in each subject >40% than Pass else Fail]
d)	Write a Function to find average of the class.
'''
class Student:
    subjects = ["Math", "Science", "English"]
    def __init__(self, n):
        self.n = n
        self.students = []
        for i in range(n):
            name = input("Name: ")
            roll = input("Roll No: ")
            marks = []
            max_marks = []
            for s in Student.subjects:
                while True:
                    scored = float(input(f"{s} Marks scored: "))
                    total  = float(input(f"{s} Max marks: "))
                    if scored < 0 or total <= 0 or scored > total:
                        print("Invalid marks")
                    else:
                        marks.append(scored)     
                        max_marks.append(total)
                        break
            
            self.students.append({
                "name"      : name,
                "roll"      : roll,
                "marks"     : marks,
                "max_marks" : max_marks
            })

    def display(self):
        print("STUDENT DETAILS")
        for s in self.students:
            print(f"Name: {s['name']}")
            print(f"Roll No: {s['roll']}")
            print("Marks:")
            for n in range(3):
                print(Student.subjects[n] , end= ": ")
                print(s["marks"][n],"\n") 

    def marks_percentage(self):
        print("MARKS PERCENTAGE")
        for s in self.students:
            total_scored = sum(s["marks"])      
            total_max    = sum(s["max_marks"])  
            total_per = (total_scored / total_max) * 100
            
            print(f"  {s['name']} (Roll: {s['roll']})")
            for sub, scored, maxm in zip(Student.subjects, s["marks"], s["max_marks"]):  
                per = (scored / maxm) * 100
                print(f"{sub}: {per}%")
            print(f"{'Overall'}: {total_per}%")
        
    def display_result(self):
        print("STUDENT RESULTS")
        for s in self.students:
            all_pass = True
            results  = []

            for sub, scored, maxm in zip(Student.subjects, s["marks"], s["max_marks"]): 
                per= (scored / maxm) * 100
                if per > 40:
                    status = "PASS"
                else:
                    status = "FAIL"
                results.append((sub, per, status))
                if status == "FAIL":
                    all_pass = False
            final = "FAIL"
            if all_pass:
                final = "PASS"
            print(f"{s['name']} (Roll: {s['roll']}) {final}")
            for sub, per, status in results:
                print(f"{sub}: {per}%  [{status}]")
            

    def class_average(self):
        total_per = 0
        for s in self.students:
            scored = sum(s["marks"])      
            maxm   = sum(s["max_marks"])
            total_per = total_per + (scored / maxm) * 100

        avg = total_per / self.n 
        print(f"Average Marks Percentage : {avg}%")
        return avg


n = int(input("Enter number of students: "))
 
classroom = Student(n)
classroom.display()
classroom.marks_percentage()
classroom.display_result()
classroom.class_average()