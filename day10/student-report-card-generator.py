#Projent On Student Report Card
students = []


# Function to calculate grade based on average
def calculate_grade(average):
    if average >= 90:
        return 'A'
    elif average >= 75:
        return 'B'
    elif average >= 60:
        return 'C'
    elif average >= 50:
        return 'D'
    else:
        return 'F'


while True:
    print("\n--- Student Report Card Generator ---")

    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")

    # Dictionary to store marks for each subject
    marks = {}
    subjects = ["Math", "Science", "English"]

    for subject in subjects:
        score = int(input(f"Enter marks for {subject}: "))
        marks[subject] = score

    # Calculate total and average
    total_marks = sum(marks.values())
    average_marks = total_marks / len(subjects)
    grade = calculate_grade(average_marks)

    # Store student record as a dictionary
    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks,
        "total": total_marks,
        "average": average_marks,
        "grade": grade
    }

    students.append(student)

    # Display report card
    print("\n--- Report Card ---")
    print(f"Name       : {name}")
    print(f"Roll No.   : {roll_no}")
    print(f"Marks      : {marks}")
    print(f"Total      : {total_marks}")
    print(f"Average    : {average_marks:.2f}")
    print(f"Grade      : {grade}")

    # Ask if user wants to add another student
    choice = input("\nDo you want to add another student? (yes/no): ").lower()
    if choice != 'yes':
        break

# Display all student report cards
print("\n===== All Student Records =====")
for student in students:
    print(
        f"\nName: {student['name']}, Roll No: {student['roll_no']}, Total: {student['total']}, Average: {student['average']:.2f}, Grade: {student['grade']}")
