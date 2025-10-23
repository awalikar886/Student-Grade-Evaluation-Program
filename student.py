# Student Grade Evaluation Program

marks = int(input("Enter the student's marks: "))

if marks >= 90:
    grade = 'A'
elif marks >= 80:
    grade = 'B'
elif marks >= 70:
    grade = 'C'
elif marks >= 60:
    grade = 'D'
else:
    grade = 'Fail'

print(f"Grade: {grade}")



# Student Grade Evaluation Program - Average Version

print("Enter marks for 5 subjects:")

marks = []
for i in range(1, 6):
    mark = float(input(f"Subject {i}: "))
    marks.append(mark)

average = sum(marks) / len(marks)

if average >= 90:
    grade = 'A'
elif average >= 80:
    grade = 'B'
elif average >= 70:
    grade = 'C'
elif average >= 60:
    grade = 'D'
else:
    grade = 'Fail'

print(f"\nAverage Marks: {average:.0f}")
print(f"Grade: {grade}")
