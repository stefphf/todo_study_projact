from sqlalchemy.orm import Session
from database import Base, engine
from sqlalchemy import Column, Integer, String

Base.metadata.create_all(bind=engine)

class TaskModel(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)

def get_task(db: Session, task_id: int):
    return db.query(TaskModel).filter(TaskModel.id == task_id).first()

def get_tasks(db: Session):
    return db.query(TaskModel).all()

def create_task(db: Session, title: str):
    task = TaskModel(title=title)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task
