# Static method = A method that belong to a class rather than any object from that class (instance)
                #    ususlly used for general utility functions
#  Instance methods = Best for operations an instace of the class (objects)
#Object methods = Best for utility functions that do not need access to class data

class Employee:
    def __init__(self, name, position):
        self.name = name
        self.position = position
    def get_info(self):
        return f"{self.name} = {self.position}"
    
    @staticmethod
    def is_valid_position(position):
        valid_position = ["Manager", "Cook", "Janitor", "Cashier"]
        return position in valid_position


employee1 = Employee("John", "Manager")
employee2 = Employee("Doe", "Cashier")
employee3 = Employee("Ram", "Cook")



print(Employee.is_valid_position("General Manager"))
print(employee1.get_info())
print(employee2.get_info())
print(employee3.get_info())