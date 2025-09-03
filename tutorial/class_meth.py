# Class methods = Allow operations related to the class itself
                # Take (cls) as the first parameter, which represent the class itself

class Student:
     
     count = 0
     total_gpa = 0 

     def __init__(self, name, gpa):
          self.name = name
          self.gpa = gpa
          Student.count += 1
          Student.total_gpa += gpa

     def get_info(self):
          return (f"{self.name} = {self.gpa}") 
     
     @classmethod
     def get_count(cls):
          return f"Total no od students are: {cls.count}"
     @classmethod
     def get_total(cls):
          if cls.count == 0:
               return 0
          else:
              return f"Average gpa is: {cls.total_gpa/cls.count}"

student1 = Student("John", 3.34)
student2= Student("Doe", 3.44)
student3 = Student("Ram", 3.64)
student4 = Student("Hari", 3.78)
print(student1.get_info())
print(student2.get_info())
print(student3.get_info())
print(student4.get_info())
print(Student.get_count())
print(Student.get_total())