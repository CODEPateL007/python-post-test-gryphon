# Create a set of 6 students (with 2 duplicates essentially means 4 unique, 2 repeated)
students_list = ["Alice", "Bob", "Charlie", "Alice", "David", "Bob"]
students_set = set(students_list)

# Print set (duplicates automatically removed)
print("Set of students:", students_set)

# Add 2 new students to set
students_set.add("Eve")
students_set.add("Frank")
print("After adding 2 students:", students_set)

print("-" * 20)

# Create a dictionary of 4 students with their marks
student_marks = {
    "John": 85,
    "Emma": 65,
    "Liam": 45,
    "Sophia": 75
}

# Loop through dictionary and check grades
for student, marks in student_marks.items():
    if marks >= 75:
        print(f"{student}: Distinction")
    elif marks >= 60:
        print(f"{student}: Pass")
    else:
        print(f"{student}: Fail")