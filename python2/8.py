#Print the grade sheet of a student for the given range of cgpa. Scan marks of five subjects and calculate the percentage.
name = 'Aditi Singh'
roll = 'R17234512' 
sap = 590025914
sub1 = int(input('Enter marks of subject1:'))
sub2 = int(input('Enter marks of subject2:'))
sub3 = int(input('Enter marks of subject3:'))
sub4 = int(input('Enter marks of subject4:'))
sub5 = int(input('Enter marks of subject5:'))
total = sub1 +sub2 + sub3+ sub4+ sub5
per = (total / 500) * 100
cgpa = per / 9.5
if cgpa >= 9.1: grade = '0'
elif cgpa >= 8.1: grade = 'A+'
elif cgpa >= 7.1: grade = 'A'
elif cgpa >= 6.1: grade = 'B+'
elif cgpa >= 5.1: grade = 'B'
elif cgpa >= 3.5: grade = 'C'
else: grade = 'F'
print('GRADESHEET')
print('NAME:',name)
print('ROLL NUMBER:',roll)
print('SAPID:',sap)
print('SEM 1')
print('Cgpa:', grade)

