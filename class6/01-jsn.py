import json

# dumps

data = {
    "user_id": 1,
    "user_name": "zaid",
    "is_active": True
}

print(data)
print("="*10+">")

new_data = json.dumps(data)
print(new_data)


new_data_2 = json.loads(new_data)
print(new_data_2)

with open("user.json", mode="w") as f:
    json.dump(data, f)

with open("user.json") as f:
    result = json.load(f)
    print(result)


#Commads for 
# powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
# Path=C:\Users\akrim\.local\bin;%Path%

# uv init env2
# uv add pydantic


#cd 01-foundations
# uv run .\foundations.py