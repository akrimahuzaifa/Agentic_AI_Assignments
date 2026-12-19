from pydantic import BaseModel, computed_field, field_validator, model_validator

class Product(BaseModel):
    price: int
    quantity: int

    #@property
    @computed_field #already have property
    def total_price(self) -> float:
        return self.price * self.quantity

prod = Product(price=5, quantity=10)
print(prod.total_price)



class Student(BaseModel):
    id: int
    name: str

    @field_validator("name")
    def validate_name(cls, dt):
        if len(dt) < 4:
            raise ValueError("Name should not less than 4 characters")
        return dt

#std = Student(id=1, name="us")


class SignupData(BaseModel):
    password: str
    confirm_password: str

    @model_validator(mode="before")
    def match_password(self):
        if self["password"] != self["confirm_password"]:
            raise ValueError("Passwords should be same")
        return self


data = SignupData(password="1234", confirm_password="123")
print(data)