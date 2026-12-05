# Getter, Setters

# @staticmethod

# class Car:
#     @staticmethod
#     def start_engine():
#         return "Engine started"

# class Corrolla(Car):
#     def __init__(self, brand_name):
#         self.brand_name = brand_name

#     def get_brand_name(self):
#         return f"Brand: {self.brand_name}"

# car = Car()
# print(Car.start_engine()) #not good practice to call static method using class name
# print(car.start_engine())

#########################

# class BankAccount:
#     def __init__(self, name, balance):
#         self.name = name
#         self.__balance = balance  

#     @property
#     def bal(self): #getter method
#         return self.__balance

#     @bal.setter
#     def bal(self, amount): #setter method
#         self.__balance += amount
#         return self.__balance
    

# acc = BankAccount("Usama", 100)
# print(acc.bal) #getter method call
# acc.bal = 200 #setter method call
# print(acc.bal) #getter method call



##################
# class BankAccount:
#     def __init__(self, name, balance):
#         self.name = name
#         self._balance = balance  


#     def bal(self):
#         return self._balance

#     def bal(self, amount): #setter method
#         self._balance += amount
#         return self._balance
    

# acc = BankAccount("Usama", 100)
# print(acc.bal) #getter method call
# acc.bal = 200 #setter method call
# print(acc.bal) #getter method call


###################

class Person:
    name = "Usama"

    def __init__(self, age):
        self.age = age

    @classmethod
    def fulname(cls):
        cls.name = "Akrima"
        return f"Full name: {cls.name}"


print(Person.name) 
prs = Person(23)
print(prs.fulname()) 
print(Person.fulname())