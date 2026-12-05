
class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance  #private

    def __get_bal(self): #private method
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount
        result = self.__get_bal()
        return result

acc = BankAccount("Usama", 100)
#print(acc.get_bal()) 

print(acc.deposit(200))