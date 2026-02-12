from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import crud
from models import TaskCreate, Task

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/tasks/", response_model=Task)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    return crud.add_task(db, task.title)

@app.get("/tasks/", response_model=list[Task])
def read_tasks(db: Session = Depends(get_db)):
    return crud.list_tasks(db)

@app.get("/tasks/{task_id}", response_model=Task)
def read_task(task_id: int, db: Session = Depends(get_db)):
    try:
        return crud.find_task(db, task_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Task not found")
