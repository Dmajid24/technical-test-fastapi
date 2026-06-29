from fastapi import FastAPI
from fastapi import Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import get_db
from app.database import engine
from app.models import Task as TaskModel
from app.database import Base
from app.schemas import TaskCreate
from app.schemas import TaskUpdate



app = FastAPI()
Base.metadata.create_all(bind=engine)


task = [
        {
            "id": 1,
            "title": "Belajar FastAPI",
            "status": "Todo"
        },
        {
            "id": 2,
            "title": "Belajar ReactJS",
            "status": "Todo"
        },
        {
            "id": 3,
            "title": "Belajar PostgreSQL",
            "status": "Todo"
        }
]





@app.get("/")
def home():
    return {"Message": "Hello, World!"}

@app.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    tasks = db.query(TaskModel).all()
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int, db: Session = Depends(get_db)):
    
        task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
        if not task:
            return {
                "Message": "Task not found"
                }
        return task

@app.post("/tasks")
def create_task(task: TaskCreate,db:Session = Depends(get_db)):

    new_task = TaskModel (
       title=task.title,
        status=task.status
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task



    

@app.put("/tasks/{task_id}")
def update_task(task_id: int, tasks: TaskUpdate,db: Session = Depends(get_db)):
    
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    
    if not task:
        return {
            "Message": "Task not found"
            }
    
    task.title = tasks.title
    task.status = tasks.status

    db.commit()
    db.refresh(task)
    return task


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    
    task = db.query(TaskModel).filter(TaskModel.id == task_id).first()
    if not task:
        return {
            "Message": "Task not found"
            }
    db.delete(task)
    db.commit()

    return {
        "Message": "Task deleted successfully"
    }
    