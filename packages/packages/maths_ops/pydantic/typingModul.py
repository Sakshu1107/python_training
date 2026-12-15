from typing import Optional
from pydantic import BaseModel, EmailStr


class User(BaseModel):
    age: int
    is_active: bool = True
    email: EmailStr
    nickname: Optional[str] = None


user_data = {
    "age": 25,
    "is_active": True
    ,"email":"patil@gmail.com"
}

user = User(**user_data)
print(user.age)
print(user.model_dump())