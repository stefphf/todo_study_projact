from repository import get_tasks, create_task, get_task
from sqlalchemy.orm import Session

def add_task(db: Session, title: str):
    return create_task(db, title)

def list_tasks(db: Session):
    return get_tasks(db)

def find_task(db: Session, task_id: int):
    task = get_task(db, task_id)
    if not task:
        raise ValueError("Task not found")
    return task
