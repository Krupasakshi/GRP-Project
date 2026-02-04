from pydantic import BaseModel, EmailStr
from datetime import datetime


class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role_id: str


class UserOut(BaseModel):
    id: str
    email: EmailStr
    role_id: str
    created_at: datetime

    class Config:
        orm_mode = True
