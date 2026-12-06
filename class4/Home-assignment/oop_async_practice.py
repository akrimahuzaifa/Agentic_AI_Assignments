# # Q1. Make a class Person with attributes name and age set in __init__. Create one object and print its attributes.
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def print_attr(self):
#         print(f"Name: {self.name}, Age: {self.age}")


# prs1 = Person("Akrima", 20)
# prs1.print_attr()



# Q2. (Encapsulation) Make a class BankAccount with a private attribute \_balance. Use a @property getter balance and a @setter that prevents setting a negative balance. Create an object, set a valid balance, then try a negative one.
class BankAccount:
    def __init__(self, balance=0):
        self._balance:int = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, newBalance):
        if newBalance < 0:
            raise ValueError("Balance cannot be negative")
        self._balance = newBalance

    def processWithdraw(self, withdrawAmount):
        if withdrawAmount <= 0:
            raise ValueError("Amount must be positive")
        self.balance -= withdrawAmount
        return self.balance

ba = BankAccount(1000)
askAgain = True

while askAgain == True:
    print(f"Current Balance: {ba.balance}")
    entry = input("Enter amount to draw (or STOP): ")
    if entry.lower() == "stop":
        break
    try:
        ba.processWithdraw(int(entry))
        print(f"Transaction Sucessfull")
        print(f"Balance now: {ba.balance}")
        askAgain = False
    except ValueError as e:
        print(f"Rejected: {e}")


