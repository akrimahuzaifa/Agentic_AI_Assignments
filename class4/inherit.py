# inheritance, encapsulation, abstraction, polymorphism

# class Person:
#     def __init__(self, name):
#         self.name = name

# prs = Person("Usama")

class Animal:
    def __init__(self, name, color, type):
        self.name = name
        self.color = color
        self.type = type

    def speak(self):
        return f"I can speak"


class Cat(Animal):
    def __init__(self, name, color, type, breed):
        super().__init__(name, color, type) #Animal class ka init method call kr dia
        self.breed = breed


animal = Animal("Elephant", "Brown", "herbivore")
cat = Cat("Cat", "White", "carnivore", "Persian") 

print(cat.speak())
