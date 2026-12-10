# # Q1. Make a class Person with attributes name and age set in __init__. Create one object and print its attributes.
# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def print_attr(self):
#         print(f"Name: {self.name}, Age: {self.age}")


# prs1 = Person("Akrima", 20)
# prs1.print_attr()

# ####################### Q1 END #############################


# # Q2. (Encapsulation) Make a class BankAccount with a private attribute \_balance. Use a @property getter balance and a @setter that prevents setting a negative balance. Create an object, set a valid balance, then try a negative one.
# class BankAccount:
#     def __init__(self, balance=0):
#         self._balance:int = balance

#     @property
#     def balance(self):
#         return self._balance

#     @balance.setter
#     def balance(self, newBalance):
#         if newBalance < 0:
#             raise ValueError("Balance cannot be negative")
#         self._balance = newBalance

#     def processWithdraw(self, withdrawAmount):
#         if withdrawAmount <= 0:
#             raise ValueError("Amount must be positive")
#         self.balance -= withdrawAmount
#         return self.balance

# ba = BankAccount(1000)
# askAgain = True

# while askAgain == True:
#     print(f"Current Balance: {ba.balance}")
#     entry = input("Enter amount to draw (or STOP): ")
#     if entry.lower() == "stop":
#         break
#     try:
#         ba.processWithdraw(int(entry))
#         print(f"Transaction Sucessfull")
#         print(f"Balance now: {ba.balance}")
#         print("Now Trying -ve value manually: -100")
#         askAgain = False
#         ba.balance = -100
#     except ValueError as e:
#         print(f"Rejected: {e}")

# ####################### Q2 END #############################


# Q3. (Property getter/setter) Make a class Temperature with a private \_celsius. Add @property celsius and a @setter that rejects values below -273.15 (absolute zero). Print the value using the getter.
class Temperature:
    def __init__(self, celtemp):
        self._celsius = celtemp

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, tempSet):
        if tempSet < -273.15:
            raise ValueError("Value cannot be less than -273.15 (absolute zero)")
        self._celsius = tempSet

tempObj = Temperature(100)
askAgain = True

while askAgain == True:
    print(f"Temperature Now: {tempObj.celsius}")
    user_temp = input("Enter Temperature to set (or STOP): ")
    if user_temp.lower() == "stop":
        break
    try:
        tempObj.celsius = float(user_temp) # typecast or this happen: Rejected:  '<' not supported between instances of 'str' and 'float'
        print(f"temp Now: {tempObj.celsius}")
        askAgain = False
    except ValueError as e:
        print("Rejected: ", e)

####################### Q3 END #############################


# # Q4. (@staticmethod) Make a class MathHelper with a static method is_even(n) that returns True for even numbers. Call it without creating an object.
# class MathHelper:

#     @staticmethod
#     def is_even(n):
#         if n % 2 == 0:
#             print(f"Number {n} is EVEN")
#             return True
#         else:
#             print(f"Number {n} is ODD")
#             return False

# user_num = int(input("Enter a number: "))
# print(MathHelper.is_even(user_num))

# ####################### Q4 END #############################


# # Q5. (@classmethod) Make a class Student with a class attribute count. Use a **init** that increments count, and a classmethod get_count() that returns the total number of Student objects created. Create 2 objects and print get_count().
# class Student:
#     # class attribute in class body 
#     count = 0
#     def __init__(self, name):
#         self.name = name
#         Student.count += 1

#     @classmethod
#     def get_count(self):
#         return Student.count

# roomA = Student("room_A")
# roomB = Student("room_B")
# # roomC = Student("room_C")
# # roomD = Student("room_D")
# # roomE = Student("room_E")

# print(f"objs count: {Student.get_count()}")

# ####################### Q5 END #############################


# # Q6. (Inheritance) Make a parent class Animal with a method speak(). Make a child class Dog that overrides speak() to print "Woof!". Create a Dog object and call speak().
# class Animal:
#     def __init__(self):
#         pass

#     def speak(self):
#         return f"I can speak"

# class Dog(Animal):
#     def speak(self):
#         return f"Woof!"

# dogObj = Dog()
# print(dogObj.speak()) 
# #animalObj = Animal()
# #print(animalObj.speak()) 

# ####################### Q6 END #############################


# # Q7. (Polymorphism) Make two classes Cat and Cow, both with a speak() method. Put one object of each in a list and loop over it, calling speak() on each

# class Cat:
#     def speak(self):
#         return f"I can Meow"

# class Cow:
#     def speak(self):
#         return f"I can Mooo"

# objList = [Cat(), Cow()]
# for obj in objList:
#     print(obj.speak())

# ####################### Q7 END #############################


# # Q8. (Abstraction) Import abc, make an abstract class Shape with an abstract method area(), and a concrete class Rectangle(Shape) that implements area() returning length \* width. Create a Rectangle and print its area.

# from abc import ABC, abstractmethod

# class Shape(ABC):

#     @abstractmethod
#     def area(self):
#         pass

#     def describe(self):
#         return f"The area is {self.area()}"

# class Rectangle(Shape):
#     def __init__(self, length, width):
#         super().__init__()
#         self.length = length
#         self.width = width

#     def area(self):
#         return self.length * self.width

# rect = Rectangle(length=20, width= 20)
# print(rect.describe())
    
# ####################### Q8 END #############################


# # Q9. (try/except/else/finally) Write a program that asks the user for a number and divides 10 by it inside a try block. Handle ZeroDivisionError with except, print the result in else, and print "Done" in finally.

# def testtry():
#     try:
#         user_num = int(input("Enter a Number: "))
#         result = 10 / user_num
#         '''NOT OPTIMISED logic'''
#         # if user_num == 0:
#         #     print(f"user entered zero: {user_num}")
#         #     raise ZeroDivisionError("NOT devisible by zero")
        
#         # result = 10 / user_num
#         # if result < 0:
#         #     raise ValueError("-ve numbers are not allowed")
#     except ZeroDivisionError:
#         print("Cannot divide by zero")
#     except ValueError:
#         print("Please enter a number")

#     except Exception as e:
#         print(f"Exception: {e}")

#     else:
#         print(f"try ELSE => {result}")
    
#     finally:
#         print("Done")

# testtry()  

# ####################### Q9 END #############################


# # Q10. (try/except) Ask the user to enter a number. Convert it with int() inside try. If the user enters non-numeric text, catch ValueError and print a friendly message.

# user_num = input("Enter any number: ")
# try:
#     user_num = int(user_num)
#     print(f"User entered a correct Value (number): {user_num}")
# except ValueError as e:
#     print(f"Please enter a numeric value. Error => {e}")

# ####################### Q10 END #############################


# # Q11. (async/await) Write an async function countdown() that prints 3, 2, 1 (each after await asyncio.sleep(1)), then "Liftoff!". Run it with asyncio.run().
# import asyncio

# async def countdown():
#     for num in range(3, 0, -1):
#         print(num)
#         await asyncio.sleep(1)
#     print("Liftoff!")
# asyncio.run(countdown())

# ####################### Q11 END #############################


# # Q12. (asyncio.gather) Write two async functions task_a() and task_b() that each sleep 1 second and print a message. Run both at the same time with asyncio.gather() inside asyncio.run().

# import asyncio

# async def task_a():
#     print("Task a started")
#     await asyncio.sleep(1)
#     print("Task A Finished")

# async def task_b():
#     print("Task B started")
#     await asyncio.sleep(1)
#     print("Task B Finished")

# async def main():
#     await asyncio.gather(task_a(), task_b())

# asyncio.run(main())


# ####################### Q12 END #############################