import json

# Create a list of 4 students
students_data = [
    {"name": "Rahul", "age": 20, "city": "Delhi", "course": "CS", "marks": 85},
    {"name": "Priya", "age": 21, "city": "Mumbai", "course": "IT", "marks": 65},
    {"name": "Amit", "age": 22, "city": "Pune", "course": "AIML", "marks": 78},
    {"name": "Neha", "age": 20, "city": "Bangalore", "course": "Data Science", "marks": 55}
]

# Save to 'students.json' with indent=4
with open("students.json", "w") as file:
    json.dump(students_data, file, indent=4)

# Read the file back
with open("students.json", "r") as file:
    loaded_students = json.load(file)

print("Students with marks > 70:")
total_students = 0

# Print specific students and count total
for student in loaded_students:
    total_students += 1
    if student["marks"] > 70:
        print(f"- {student['name']} ({student['marks']} marks)")

print(f"\nTotal number of students: {total_students}")