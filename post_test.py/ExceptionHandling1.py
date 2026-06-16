class InvalidAgeError(Exception):
    pass

class InvalidMarksError(Exception):
    pass

try:
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    marks = float(input("Enter student marks: "))

    if age < 15 or age > 30:
        raise InvalidAgeError("Age must be between 15 and 30.")
    
    if marks < 0 or marks > 100:
        raise InvalidMarksError("Marks must be between 0 and 100.")
        
    print("Student registered successfully!")

except InvalidAgeError as e:
    print(f"Age Error: {e}")
except InvalidMarksError as e:
    print(f"Marks Error: {e}")
except ValueError:
    print("Invalid input! Please enter numerical values for age and marks.")
finally:
    print("Registration process finished.")