
students = []

while True:
    name = input("Enter student name: ")

    math_score = float(input("Enter Math score: "))
    english_score = float(input("Enter English score: "))
    computer_score = float(input("Enter Computer Science score: "))

    total = math_score + english_score + computer_score
    average = total / 3

    student = {
        "name": name,
        "math": math_score,
        "english": english_score,
        "computer": computer_score,
        "total": total,
        "average": round(average, 2)
    }

    students.append(student)

    print("\nStudent registered successfully!")

    choice = input("Register another student? (yes/no): ")

    if choice.lower() != "yes":
        break

print("\n===== STUDENT RECORDS =====")

for student in students:
    print("Name:", student["name"])
    print("Total:", student["total"])
    print("Average:", student["average"])
    print ("Grade:",  student["grade"])
    print("----------------------")

print("Total students registered:", len(students))
