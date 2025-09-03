# Magic Method = Dunder methods (double underscore) __init__, __str__, __eq__
                # They are automatically called by many of Python's built-in operations
#               They allow developers to define or customize the behavior of objects


class Student:
    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        
    def __str__(self):
        return f"name: {self.name} gpa: {self.gpa}"
    
    def __eq__(self, other):
        return self.name == other.name
    
    def __gt__(self, other):
        return self.gpa > other.gpa
    
    def __add__(self, other):
        return f"{self.gpa + other.gpa} gpa"
    
    def __contains__(self, keyword):
        return keyword in self.name
    
    def __getitem__(self,key):
        if key == "name":
            return self.name

student1 = Student("John", 3.2)
student2 = Student("Doe", 2.0)
print(student1)
print(student1 == student2)
print(student1 > student2)
print(student1 + student2)
print("John" in student1)

print(student2['name'])