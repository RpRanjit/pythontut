# class variable = shared among all instances of a class
#                  Defined outside the constructor
#                  Allow you to share data among all objects created from that class

class Student:

    class_year =2024
    num_students = 0

    def __init__(self, name, age):
         self.name = name       
         self.age =age
         Student.num_students += 1


student1 = Student("John", 24)
student2 = Student("Ram",19)
student3 = Student("Doe", 44)

print(student1.name)
print(Student.class_year)
print(student2.class_year)
print(Student.num_students)


print(f"My graduating class of {Student.class_year} has {Student.num_students} students.")

print(student1.name)
print(student2.name)
print(student3.name)