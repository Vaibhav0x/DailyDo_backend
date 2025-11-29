from pydantic import BaseModel, EmailStr
from typing import List, Optional


class TodoBase(BaseModel):
    title: str


class TodoCreate(TodoBase):
    pass


class TodoOut(TodoBase):
    id: int
    completed: bool

    class Config:
        from_attributes = True


class UserBase(BaseModel):
    name: str
    email: EmailStr


class UserCreate(UserBase):
    password: str


class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    user_id: Optional[int] = None
