# 0bject  = A "bundle" of related attributes (variables) and methods (functions)
            # Ex. phone, cup, book
#           You need a "class" to create many object
# class= (blueprint) ussed to design the structure and layout of an object


from car import Car
        
car1 = Car("Toyota", 2024, "black", False)
car2 = Car("Mustang", 2019, "blue", True)
car1.drive()
car2.describe()