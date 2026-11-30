"""
Student Record and Academic Management System
Computational Thinking and Basic Programming - Unit 1

A simple console-based menu-driven application that allows the user to:
1. Add student information
2. Display student records
3. Search student details
4. Calculate average marks
5. Display grades
6. Exit the application
"""

# Global data store
# Each student is represented as a dictionary containing:
# roll_no, name, department, semester, marks, attendance

students = []


def calculate_average(marks):
    """Calculate and return the average of subject marks."""
    return sum(marks) / len(marks)


def calculate_grade(average):
    """Calculate grade based on average marks."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    elif average >= 40:
        return "E"
    else:
        return "F"


def add_student():
    """Add a new student record."""
    print("\n--- Add Student Record ---")

    roll_no = input("Enter Roll Number: ").strip()

    # Roll number must be unique
    for student in students:
        if student["roll_no"] == roll_no:
            print(f"Error: Student with Roll Number '{roll_no}' already exists.")
            return

    name = input("Enter Student Name: ").strip()
    department = input("Enter Department: ").strip()
    semester = input("Enter Semester: ").strip()

    try:
        attendance = float(input("Enter Attendance Percentage: ").strip())

        if attendance < 0 or attendance > 100:
            print("Error: Attendance must be between 0 and 100.")
            return

    except ValueError:
        print("Error: Please enter a valid attendance percentage.")
        return

    marks = []

    try:
        number_of_subjects = int(input("Enter Number of Subjects: ").strip())

        if number_of_subjects <= 0:
            print("Error: Number of subjects must be positive.")
            return

        for i in range(number_of_subjects):
            mark = float(input(f"Enter marks for Subject {i + 1}: ").strip())

            if mark < 0 or mark > 100:
                print("Error: Marks must be between 0 and 100.")
                return

            marks.append(mark)

    except ValueError:
        print("Error: Please enter valid numbers.")
        return

    student = {
        "roll_no": roll_no,
        "name": name,
        "department": department,
        "semester": semester,
        "marks": marks,
        "attendance": attendance
    }

    students.append(student)
    print(f"Student '{name}' added successfully.")


def display_students():
    """Display all student records."""
    print("\n--- Student Records ---")

    if not students:
        print("No student records available.")
        return

    print(
        f"{'Roll No':<10}{'Name':<20}{'Department':<15}"
        f"{'Semester':<10}{'Average':<10}{'Grade':<8}{'Attendance':<12}"
    )
    print("-" * 85)

    for student in students:
        average = calculate_average(student["marks"])
        grade = calculate_grade(average)

        print(
            f"{student['roll_no']:<10}{student['name']:<20}"
            f"{student['department']:<15}{student['semester']:<10}"
            f"{average:<10.2f}{grade:<8}{student['attendance']:<12.2f}"
        )


def search_student():
    """Search for a student by Roll Number or Name."""
    print("\n--- Search Student ---")

    keyword = input("Enter Roll Number or Student Name: ").strip().lower()

    results = [
        student for student in students
        if keyword == student["roll_no"].lower()
        or keyword in student["name"].lower()
    ]

    if not results:
        print("No matching student found.")
        return

    for student in results:
        average = calculate_average(student["marks"])
        grade = calculate_grade(average)

        print("\nStudent Details")
        print("-" * 30)
        print(f"Roll Number : {student['roll_no']}")
        print(f"Name        : {student['name']}")
        print(f"Department  : {student['department']}")
        print(f"Semester    : {student['semester']}")
        print(f"Marks       : {student['marks']}")
        print(f"Average     : {average:.2f}")
        print(f"Grade       : {grade}")
        print(f"Attendance  : {student['attendance']:.2f}%")


def display_average():
    """Calculate and display average marks for a student."""
    print("\n--- Calculate Average Marks ---")

    roll_no = input("Enter Roll Number: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            average = calculate_average(student["marks"])
            print(f"Student Name: {student['name']}")
            print(f"Average Marks: {average:.2f}")
            return

    print("Error: Student Roll Number not found.")


def display_grade():
    """Calculate and display the grade of a student."""
    print("\n--- Display Grade ---")

    roll_no = input("Enter Roll Number: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            average = calculate_average(student["marks"])
            grade = calculate_grade(average)

            print(f"Student Name: {student['name']}")
            print(f"Average Marks: {average:.2f}")
            print(f"Grade: {grade}")
            return

    print("Error: Student Roll Number not found.")


def display_menu():
    """Display the main menu."""
    print("\n===== STUDENT RECORD AND ACADEMIC MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Student Records")
    print("3. Search Student")
    print("4. Calculate Average Marks")
    print("5. Display Grade")
    print("6. Exit")


def main():
    """Main program loop."""
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            display_average()
        elif choice == "5":
            display_grade()
        elif choice == "6":
            print(
                "Thank you for using the Student Record and "
                "Academic Management System. Goodbye!"
            )
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
