import json

# dump, load

data = {
    "name": "Ali",
    "age": 20,
    "isActive": True,
    "skills": ["SQL", "Python"]
}

# result = json.dumps(data)
# print(type(result))

# result2 = json.loads(result)
# print(type(result2))

from pathlib import Path
file_path = Path(__file__).parent / "user.json"
with open(file_path, "w") as f:
    json.dump(data, f)