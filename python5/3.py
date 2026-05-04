'''WAP to input a list of scores for N students in a list data type. Find the score of the runner-up and print the output.

Sample Input

N = 5

Scores= 2 3 6 6 5

Sample output

5

Note: Given list is [2, 3, 6, 6, 5]. The maximum score is 6, second maximum is 5. Hence, we print 5 as the runner-up score.'''

n = int(input("Enter number of students: "))

sinput = input("Enter scores separated by space: ").split()

scores = []

for value in sinput:
    scores.append(int(value))

scores = set(scores)
scores = list(scores)
scores.sort()

runnerup = scores[-2]
print(runnerup)
