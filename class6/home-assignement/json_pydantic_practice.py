# Q1. json.dumps: Make a Python dictionary (name, age, city). Convert it to a JSON string using json.dumps() and print the result along with its type.
import json

data = {
    "name": "Akrima",
    "age": 30,
    "city": "Karachi",
    "isActive": True
}

print(f"dictionary: {data}")
print(f"dictionary: {type(data)}")
print("="*10+">")

json_data = json.dumps(data)

print(f"JSON TYPE: {type(json_data)}")
print(f"JSON: {json_data}")

####################### Q1 END #############################


# Q2. json.loads: Take the JSON string '{"name": "Ali", "age": 25}' and convert it back to a Python dictionary using json.loads(). Print its type and the value of "name".

payload = '{"name": "Ali", "age": 25}'
print(type(payload))
py_dict = json.loads(payload)
print(f"TYPE: {type(py_dict)}\nName: {py_dict['name']}")

####################### Q2 END #############################


# Q3. json.dump: Create a dictionary of 3 students and their marks. Write it to a file "students.json" using json.dump().

students_dict = {
    "std1": {
        "Name": "Akrima",
        "Marks": 98
    },
    "std2": {
        "Name": "Hammad",
        "Marks": 74
    },
    "std3": {
        "Name": "Daniyal",
        "Marks": 80
    },
}

print(f"std Dictionary: {students_dict}")


with open("students.json", mode="w") as f:
    json.dump(students_dict, f)

####################### Q3 END #############################


# Q4. json.load: Read the "students.json" file you created using json.load() and print the dictionary, then print one student's marks.
with open("students.json") as f:
    result = json.load(f)
    print(f"TYPE: {type(result)}\nRESULT: {result}")
    print(f"\nMarks: {result["std1"]["Marks"]}")

####################### Q4 END #############################


# Q5. uv: Write the two terminal commands (as comments) that: (a) create a new project folder using "uv init", and (b) add the pydantic package using "uv add". Then write one line explaining what each command does.

# uv init new_project
# it creates a vitual environment and maintain the dependencies itself like we we manually with pip freeze requirement.txt and also creates a virtual environment in order to avoid version conflicts  betweeen projects. Creates a new uv project named new_project with project metadata such as pyproject.toml.


# uv add pydantic
# it add the required modules to the project virtual environment and keep it isolated to project iteself like a we do in venv virtual environment. Its Adds Pydantic as a project dependency and updates the project's dependency/lock files.

####################### Q5 END #############################


# Q6. Pydantic BaseModel: Import BaseModel. Make a class User(BaseModel) with fields name (str) and age (int). Create a User object and print its name and age.
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

usr = User(name="Akrima", age=30)
print(f"Name: {usr.name}\nAge: {usr.age}")

####################### Q6 END #############################


# Q7. Pydantic Field: Import Field. Make a class Product(BaseModel) with name (str) and price (float) where price uses Field(gt=0, description="Price must be positive"). Create an object with a valid price and print it.
from pydantic import BaseModel, Field

class Product(BaseModel):
    name: str
    price: float = Field(gt=0, description="Price must be positive")

prd = Product(name="Graphics Card", price=59000)
print(f"Product Name: {prd.name}\nProduct Price: {prd.price}")

###################### Q7 END #############################


# Q8. field_validator: Make a class Person(BaseModel) with name and age. Add a @field_validator("age") that raises a ValueError if age is less than 0. Test with a valid and an invalid age (catch the error).
from pydantic import BaseModel, field_validator

class Person(BaseModel):
    name: str
    age: int

    @field_validator("age")
    def validate_name(cls, dt):
        if dt < 0:
            raise ValueError("Age cannot be less zero")
        return dt
#prs = Person(name="Akrima", age=-5) #negative age test
prs = Person(name="Akrima", age=30)
print(f"name: {prs.name}\nAge: {prs.age}")

try:
    Person(name="Akrima", age=-5)
except Exception as error:
    print("Invalid age rejected:")
    print(error)

####################### Q8 END #############################


# Q9. model_validator: Make a class Trip(BaseModel) with start and end (both ints, e.g. year). Add a @model_validator(mode="after") that raises ValueError if end is not greater than start. Test with valid and invalid values.
from pydantic import BaseModel, model_validator

class Trip(BaseModel):
    start: int
    end: int

    @model_validator(mode='after')
    def validate_end(self):
        if self.end <= self.start:
            raise ValueError("End is not greater than start")
        return self

#trip_obj = Trip(start=2026, end=2025) #less end to test the logic
trip_obj = Trip(start=2026, end=2027)
print(f"start: {trip_obj.start}\nend: {trip_obj.end}")

try:
    Trip(start=2026, end=2026)
except Exception as error:
    print("Invalid trip rejected:")
    print(error)


####################### Q9 END #############################


# Q10. computed_field: Make a class Person(BaseModel) with first_name and last_name. Add a @computed_field that returns full_name = first_name + " " + last_name. Create an object and print its full_name.
from pydantic import BaseModel, computed_field

class Person(BaseModel):
    first_name: str
    last_name: str

    @computed_field #already have property
    def full_name(self) -> str:
        name = self.first_name + " " + self.last_name
        return name

prs = Person(first_name="Akrima", last_name="Huzaifa")
print(prs.full_name)

####################### Q10 END #############################