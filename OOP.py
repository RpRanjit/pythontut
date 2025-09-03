# OOP = object oriented programming
class Glass:
    amount = 49
    def fill(self, fill_amount):
      self.amount = self.amount + fill_amount
      if(self.amount > 100):
        print("Overflow")
      else:
        print(f"amount is {self.amount}")

    def empty(self, emp_amt):
       self.amount -= emp_amt
       print(f"amount is {self.amount}")

    def inspect(self):
       print(f"amount is {self.amount}")

    def __str__(self):
       return (f"Glass is {self.amount}%full")


# (double underscore __ is also known as dundun
# and _ single  underscore is use to throw garbage value)
    def __init__(self):
      self.amount= int(input("Enter amount"))

a = Glass()

print(a)
# a.fill(50)
# b = Glass()
# a.fill(30)
# a.inspect()
# b.inspect()



    