# # Q1. json.dumps: Make a Python dictionary (name, age, city). Convert it to a JSON string using json.dumps() and print the result along with its type.
import json

# data = {
#     "name": "Akrima",
#     "age": 30,
#     "city": "Karachi",
#     "isActive": True
# }

# print(f"dictionary: {data}")
# print(f"dictionary: {type(data)}")
# print("="*10+">")

# json_data = json.dumps(data)

# print(f"JSON TYPE: {type(json_data)}")
# print(f"JSON: {json_data}")

# ####################### Q1 END #############################


# # Q2. json.loads: Take the JSON string '{"name": "Ali", "age": 25}' and convert it back to a Python dictionary using json.loads(). Print its type and the value of "name".

# payload = '{"name": "Ali", "age": 25}'
# print(type(payload))
# py_dict = json.loads(payload)
# print(f"TYPE: {type(py_dict)}\nName: {py_dict['name']}")

# ####################### Q2 END #############################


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


####################### Q5 END #############################