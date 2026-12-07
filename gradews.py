students = []
grades = []

nextStudent = (input("ENter the next students name (enter 99 to quit): "))
nextGrade = float(input(f"Enter the {nextStudent}'s grade: "))

while nextStudent != "99":
    students.append([nextStudent, nextGrade])
    grades.append(nextGrade)
    nextStudent = input("Enter the next students name (enter 99 to quit): ")
    nextGrade = float(input(f"Enter the {nextStudent}'s grade: "))


sum = 0
for element in grades:
    sum += element

average = sum / len(grades)

print(f"there appear to be {len(students)} students in the class and the average is {average}")

print(students)
print(grades)