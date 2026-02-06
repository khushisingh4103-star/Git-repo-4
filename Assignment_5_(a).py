students = {"Alice": 85, "Bobby": 78, "Chloe": 92, "Dong": 88}

name = input("Enter the student's name: ").title()

if name in students:
    print(name + "'s marks: " + str(students[name]))
else:
    print("Student not found.")

