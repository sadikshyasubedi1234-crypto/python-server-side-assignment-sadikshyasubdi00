students = []

n = int(input("Enter number of students: "))

for i in range(n):
    name = input(f"Enter name of student {i+1}: ")
    students.append(name)

with open("students.txt", "w") as file:
    for student in students:
        file.write(student + "\n")

print("\nStudent names saved to file successfully!\n")

print("Reading from file...\n")

with open("students.txt", "r") as file:
    content = file.read()

print("List of Students:")
print(content)