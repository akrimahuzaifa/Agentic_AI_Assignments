assignment
Python - OOP, Decorators, Async & Error Handling
Muhammad Usama Nawaz
•
6:55 AM
12 points
|
Due Dec 11, 1:59 PM
Complete all the programs below in a single Python file named oop_async_practice.py.

- Use input() wherever the program asks the user to enter something.
- Test every program by running it with at least two different inputs.
- Put a comment at the top of each program with its question number (e.g. # Q1).

Submission: Upload your oop_async_practice.py file to this assignment before the deadline.

---

## QUESTIONS

Q1. Make a class Person with attributes name and age set in **init**. Create one object and print its attributes.

Q2. (Encapsulation) Make a class BankAccount with a private attribute \_balance. Use a @property getter balance and a @setter that prevents setting a negative balance. Create an object, set a valid balance, then try a negative one.

Q3. (Property getter/setter) Make a class Temperature with a private \_celsius. Add @property celsius and a @setter that rejects values below -273.15 (absolute zero). Print the value using the getter.

Q4. (@staticmethod) Make a class MathHelper with a static method is_even(n) that returns True for even numbers. Call it without creating an object.

Q5. (@classmethod) Make a class Student with a class attribute count. Use a **init** that increments count, and a classmethod get_count() that returns the total number of Student objects created. Create 2 objects and print get_count().

Q6. (Inheritance) Make a parent class Animal with a method speak(). Make a child class Dog that overrides speak() to print "Woof!". Create a Dog object and call speak().

Q7. (Polymorphism) Make two classes Cat and Cow, both with a speak() method. Put one object of each in a list and loop over it, calling speak() on each.

Q8. (Abstraction) Import abc, make an abstract class Shape with an abstract method area(), and a concrete class Rectangle(Shape) that implements area() returning length \* width. Create a Rectangle and print its area.

Q9. (try/except/else/finally) Write a program that asks the user for a number and divides 10 by it inside a try block. Handle ZeroDivisionError with except, print the result in else, and print "Done" in finally.

Q10. (try/except) Ask the user to enter a number. Convert it with int() inside try. If the user enters non-numeric text, catch ValueError and print a friendly message.

Q11. (async/await) Write an async function countdown() that prints 3, 2, 1 (each after await asyncio.sleep(1)), then "Liftoff!". Run it with asyncio.run().

Q12. (asyncio.gather) Write two async functions task_a() and task_b() that each sleep 1 second and print a message. Run both at the same time with asyncio.gather() inside asyncio.run().
