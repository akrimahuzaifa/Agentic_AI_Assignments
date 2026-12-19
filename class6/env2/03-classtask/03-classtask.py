from pydantic import BaseModel, Field
from typing import Optional

class Student(BaseModel):
    student_id: int
    full_name: str = Field(min_length=3, max_length=20)
    age: int = Field(ge=16)
    cgpa: float = Field(ge=0.0, le=4.0)
    scholarship: bool
    phone_number: Optional[str] = None

std_dict = {
    "student_id": "105",
    "full_name": "Akrima",
    "age": 30,
    "cgpa": 3.87,
    "scholarship": True
}

std = Student(**std_dict)
print(type(std.student_id))


std_dict2 = {
    "student_id": "105",
    "full_name": "Akrima",
    "age": 15,
    "cgpa": 4.87,
    "scholarship": True
}

std2 = Student(**std_dict2)
print(std2)