from fastapi import FastAPI
from database import Base, engine

# ⭐ Import all models
from models.user import User
from models.role import Role
from models.permission import Permission
from models.task import Task
from models.role_permission import RoleHasPermission

from routers import auth_router, task_router

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth_router.router)
app.include_router(task_router.router)

@app.get("/")
def home():
    return {"message": "Task Manager API Running"}