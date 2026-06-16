class Person:
    def walk(self):
        print("I am walking.")

    def talk(self):
        print("I am talking.")

class Teacher(Person):
    def teach(self):
        print("I am teaching Python.")

class Student(Person):
    def study(self):
        print("I am studying for my exam.")

# Creating objects and calling methods
teacher = Teacher()
student = Student()

print("--- Teacher ---")
teacher.walk()   # Inherited method
teacher.talk()   # Inherited method
teacher.teach()  # Specific method

print("\n--- Student ---")
student.walk()   # Inherited method
student.talk()   # Inherited method
student.study()  # Specific method