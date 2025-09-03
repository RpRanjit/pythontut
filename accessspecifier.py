
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance
    def deposit(self, amount):
        self.__balance += amount
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient Balance")
    # @property
    # def get_balance(self):
    #     return self.__balance

    # @property
    def balance(self):
        return self.__balance


my_account = BankAccount(1000)
# print(dir(my_account))
my_account.deposit(500)
my_account.withdraw(100)
print(my_account.balance)
# my_account._BankAccountbalance = 100000
# print(my_account._BankAccountbalance)



# @property read only property getter / write for setter