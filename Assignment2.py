# Program Name: Assignment2.py
# Course: IT3883/Section 01
# Student Name: Blayne Jarrett
# Assignment Number: Lab2
# Due Date: 09/19/ 2025
# Purpose: Performs file handling,recursive functions, lambdas
# Resources: Youtube, Geeks4Geeks

students = []   #Creates empty list for student data
with open("Assignment2input.txt","r") as file:
    for line in file:
        parts = line.strip().split()  #Opens and strips each file line
        name = parts[0]
        scores = list(map(float, parts[1:]))
        average = sum(scores) / len(scores)
        students.append((name, average))  #Calculates scores and appends them to student list.

    
students.sort(key=lambda x: x[1], reverse=True)
for name, avg in students:
    print(f"{name} {avg:.2f}")  #Prints and formats code to two decimal places
    