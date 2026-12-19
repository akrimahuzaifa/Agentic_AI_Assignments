from pydantic import BaseModel, Field, EmailStr
from typing import Optional

class Employee(BaseModel):
    id: int
    email: EmailStr
    name: str = Field(min_length=3, max_length=12)
    #department: str | None = "General"
    department: Optional[str] = "General"
    salary: float = Field(ge=10000)


empl = Employee(id=1, name="usama", salary=12000, email="usam")
print(empl)