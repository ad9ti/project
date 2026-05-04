# Write a program which takes any date as input and display next date of the calendar
day= int(input('Enter the day no: '))
month= int(input('Enter the month no: '))
year= int(input('Enter the year: '))

days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    days_in_month[1] = 29

if day < days_in_month[month-1]:
    day = day + 1
    
else:
    day = 1

if month == 12:
    month = 1
    year = year + 1
else:
    month = month + 1

print('next date:',day, month, year)