from pydantic import BaseModel


class  User(BaseModel):
    id: int 
    username: str
    email: str
    is_active: bool = True
    #items: list[str]


user = User(id="1", username="zaid", email="zaid@gmail.com")
print(user)
print(type(user.id))