from pydantic import BaseModel
from datetime import datetime


class TaskCreate(BaseModel):
    title: str
    description: str | None
    priority: str


class TaskOut(BaseModel):
    id: str
    title: str
    description: str | None
    status: str
    priority: str
    owner_id: str
    created_at: datetime

    class Config:
        orm_mode = True
