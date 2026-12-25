Python - JSON, uv & Pydantic (Field, Validators, Computed Field)
Muhammad Usama Nawaz
•
Dec 21
10 points
|
Due 1:59 PM
Complete all programs below in one file named json_pydantic_practice.py.

- For pydantic questions, first install pydantic (pip install pydantic) or use uv add pydantic.
- Put a comment with the question number (e.g. # Q1) above each program.
- Test every program by running it.
- Upload the .py file before the deadline.

---

## QUESTIONS

Q1. json.dumps: Make a Python dictionary (name, age, city). Convert it to a JSON string using json.dumps() and print the result along with its type.

Q2. json.loads: Take the JSON string '{"name": "Ali", "age": 25}' and convert it back to a Python dictionary using json.loads(). Print its type and the value of "name".

Q3. json.dump: Create a dictionary of 3 students and their marks. Write it to a file "students.json" using json.dump().

Q4. json.load: Read the "students.json" file you created using json.load() and print the dictionary, then print one student's marks.

Q5. uv: Write the two terminal commands (as comments) that: (a) create a new project folder using "uv init", and (b) add the pydantic package using "uv add". Then write one line explaining what each command does.

Q6. Pydantic BaseModel: Import BaseModel. Make a class User(BaseModel) with fields name (str) and age (int). Create a User object and print its name and age.

Q7. Pydantic Field: Import Field. Make a class Product(BaseModel) with name (str) and price (float) where price uses Field(gt=0, description="Price must be positive"). Create an object with a valid price and print it.

Q8. field_validator: Make a class Person(BaseModel) with name and age. Add a @field_validator("age") that raises a ValueError if age is less than 0. Test with a valid and an invalid age (catch the error).

Q9. model_validator: Make a class Trip(BaseModel) with start and end (both ints, e.g. year). Add a @model_validator(mode="after") that raises ValueError if end is not greater than start. Test with valid and invalid values.

Q10. computed_field: Make a class Person(BaseModel) with first_name and last_name. Add a @computed_field that returns full_name = first_name + " " + last_name. Create an object and print its full_name.
