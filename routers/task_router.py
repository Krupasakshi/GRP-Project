from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from fastapi import Depends
from app.security import oauth2_scheme

from database import get_db
from models.task import Task
from schemas.task_schema import TaskCreate

router = APIRouter(prefix="/tasks")


@router.post("/")
def create_task(task: TaskCreate, owner_id: str, db: Session = Depends(get_db)):

    new_task = Task(**task.dict(), owner_id=owner_id)

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


@router.get("/tasks")
def get_tasks(token: str = Depends(oauth2_scheme)):
    return {"message": "Tasks list"}


@router.get("/")
def list_tasks(
    status: str | None = None,
    priority: str | None = None,
    limit: int = 10,
    offset: int = 0,
    db: Session = Depends(get_db)
):

    query = db.query(Task)

    if status:
        query = query.filter(Task.status == status)

    if priority:
        query = query.filter(Task.priority == priority)

    return query.offset(offset).limit(limit).all()
