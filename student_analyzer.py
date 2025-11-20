# student_analyzer.py
import pandas as pd
import matplotlib.pyplot as plt

class Student:
    def __init__(self, name, score, hours):
        self.name = name
        self.score = score
        self.hours = hours
        self.grade = self.calculate_grade()

    def calculate_grade(self):
        if self.score >= 90:
            return 'A'
        elif self.score >= 80:
            return 'B'
        elif self.score >= 70:
            return 'C'
        elif self.score >= 60:
            return 'D'
        else:
            return 'F'

class Analyzer:
    def __init__(self, csv_file):
        self.df = pd.read_csv(csv_file)
        self.students = [Student(row['Name'], row['Score'], row['Hours_Studied']) 
                         for _, row in self.df.iterrows()]

    def show_statistics(self):
        scores = [s.score for s in self.students]
        print("Mean Score:", round(sum(scores)/len(scores), 2))
        print("Max Score:", max(scores))
        print("Min Score:", min(scores))

    def grade_distribution(self):
        grades = [s.grade for s in self.students]
        dist = {g: grades.count(g) for g in set(grades)}
        print("Grade Distribution:", dist)
        return dist

    def plot_distribution(self):
        dist = self.grade_distribution()
        plt.bar(dist.keys(), dist.values(), color='skyblue')
        plt.title("Grade Distribution")
        plt.xlabel("Grades")
        plt.ylabel("Number of Students")
        plt.savefig("grade_distribution.png")
        plt.show()

if __name__ == "__main__":
    analyzer = Analyzer("students.csv")
    analyzer.show_statistics()
    analyzer.plot_distribution()
