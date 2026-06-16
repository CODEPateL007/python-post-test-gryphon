import os

file_name = "employees.txt"

# Write 5 employees
with open(file_name, "w") as file:
    file.write("Alice - $50000\n")
    file.write("Bob - $60000\n")
    file.write("Charlie - $55000\n")
    file.write("David - $70000\n")
    file.write("Eve - $65000\n")

# Read and print the file
print("--- Initial File ---")
with open(file_name, "r") as file:
    print(file.read())

# Append 2 more employees
with open(file_name, "a") as file:
    file.write("Frank - $72000\n")
    file.write("Grace - $48000\n")

# Read and print updated file
print("--- Updated File ---")
with open(file_name, "r") as file:
    print(file.read())

# Check if file exists and delete
if os.path.exists(file_name):
    print("File exists. Deleting now...")
    os.remove(file_name)
    print("File deleted successfully.")
else:
    print("File does not exist.")