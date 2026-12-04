# Q1. Ask the user for their age. Print "Adult" if 18 or above, otherwise "Minor".
user_age = int(input("Please enter your age: "))
if user_age < 18:
    print("Minor")
else:
    print("Adult")
# status = "Adult" if user_age >= 18 else "Minor"
# print(status)

# Q2. Ask for a number and print whether it is positive, negative, or zero.
user_num = int(input("Please enter a number: "))
if user_num > 0:
    print("Positive")
elif user_num < 0:
    print("Negative")
else:
    print("Zero")


# Q3. Ask for marks (0-100) and print the grade: A (80+), B (60-79), C (40-59), else "Fail".
user_marks = int(input("Please enter your marks: "))
while user_marks > 100 or user_marks < 0:
    print("Please enter 0-100 number.")
    user_marks = int(input("Please enter your marks: "))
    continue
else:
    if user_marks >= 80:
            print("Grade: A")
    elif user_marks >= 60:
        print("Grade: B")
    elif user_marks >= 40:
        print("Grade: C")
    else:
        print("Fail")


# Q4. Use a for loop to print the numbers from 1 to 20, but skip the number 13 (use continue).
for num in range(1, 21):
    if num == 13:
        continue
    else:
        print(num) 


# Q5. Use a for loop over the list ["apple", "banana", "mango"] and print each item in uppercase.
fruits = ["apple", "banana", "mango"]
for fruit in fruits:
    print(fruit.upper())


# Q6. Use a while loop to print numbers from 1 to 10.
num = 1
while num <= 10:
    print(num)
    num += 1

# Q7. Use a while loop to ask the user to keep entering a word until they type "stop", then print all the words they entered.
user_storage = []
user_input = input("Please enter a word (or type 'stop' to exit): ")

while user_input.lower() != 'stop':
    user_storage.append(user_input)
    user_input = input("Please enter a word (or type 'stop' to exit): ")
    continue
else:
    print("You have entered the following words: ", user_storage)


# Q8. Write a function add(a, b) that returns the sum of two numbers. Call it with two numbers and print the result.
def add(a, b):
    return a + b

print(add(5, 10))
print(add(3, 7))


# Q9. Write a function greet(name) that prints "Hello, {name}". Ask the user for their name and call the function.
def greet(name):
    print(f"Hello, {name}")

user_name = input("Please enter your name: ")
greet(user_name)


# Q10. Write a function is_even(n) that returns True if a number is even, else False. Test it with a number from the user.
def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False

user_number = int(input("Please enter a number: "))
print(f"The number {user_number} is {'even' if is_even(user_number) else 'odd'}.")


# Q11. Make a class Student with attributes name and marks (set in __init__). Create one object and print its attributes.
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

# user_name = input("Please enter your name: ")
# user_marks = int(input("Please enter your marks: "))
# obj = Student(user_name, user_marks)
obj = Student("Akrima", 90)
print(f"Name: {obj.name}, Marks: {obj.marks}")


# Q12. Add a method display() to the Student class that prints the student's name and marks. Call it on the object.
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display(self):
        print(f"Name: {self.name}, Marks: {self.marks}")

std_1 = Student("Akrima", 90)
std_1.display()
std_2 = Student("Usama", 80)
std_2.display()


