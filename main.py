# -----------------------------------------
# Student Grade Manager Program
# Demonstrates: variables, sequences, loops,
# conditions, functions, f-strings, try/except
# -----------------------------------------

# Variables of different types
school_name = "Anaheim High School"   # str
max_score = 100                       # int
passing_grade = 60.0                  # float
is_active = True                      # bool

# A list to store student names
students = ["Alice", "Bob", "Charlie"]

# A dictionary to store student names and their grades
grades = {
    "Alice": 92,
    "Bob": 78,
    "Charlie": 55
}

# This function checks if a student passed or failed


def check_pass(grade):
    """Return 'Pass' or 'Fail' based on grade."""
    if grade >= passing_grade:
        return "Pass"
    else:
        return "Fail"

# This function safely gets a student's grade using try/except


def get_grade(student_name):
    """Return the grade for a student, or handle missing student error."""
    try:
        return grades[student_name]
    except KeyError:
        print(f"Error: '{student_name}' is not in the gradebook.")
        return None


# Main program starts here
print(f"Welcome to the {school_name} Grade Manager!")

# This loop goes through each student and prints their grade and status
for student in students:
    grade = get_grade(student)
    if grade is not None:
        status = check_pass(grade)
        print(f"{student} scored {grade} — {status}")

# Let the user add a new student
print("\nAdd a new student to the gradebook!")

new_name = input("Enter student name: ")

try:
    # Convert input to float (this might cause ValueError if invalid)
    new_grade = float(input("Enter their grade (0-100): "))
    grades[new_name] = new_grade
    students.append(new_name)
    print(f"Added {new_name} with grade {new_grade}.")
except ValueError:
    print("Invalid grade! Please enter a number.")

# Show updated gradebook
print("\nUpdated Gradebook:")
for name, grade in grades.items():
    print(f"{name}: {grade}")
