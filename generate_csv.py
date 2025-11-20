import csv
import random

# Number of students to generate
num_students = 50

# Generate student names (Student1, Student2, ...)
students = [f"Student{i+1}" for i in range(num_students)]

# Create CSV file
with open("students.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Score", "Hours_Studied"])
    
    for student in students:
        score = random.randint(60, 100)       # Score between 60 and 100
        hours = random.randint(5, 15)         # Hours studied between 5 and 15
        writer.writerow([student, score, hours])

print(f"Generated students.csv with {num_students} students!")
