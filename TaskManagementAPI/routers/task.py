from fastapi import FastAPI, APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models 
from schemas import TaskPostSchema, TaskPatchSchema

task = APIRouter()

models.Base.metadata.create_all(bind = engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@task.get("/")
def root():
    return {"msg" : "task page"}

@task.get("/{id}", status_code = 200)
def get_task(id : int, db : Session = Depends(get_db)):
    task = db.get(models.TaskTable, id)
    if task is None:
        raise HTTPException(status_code = 404, detail = 'resource not found')
    return {'data' : task}

@task.post("/", status_code = 201)
def create_task(data : TaskPostSchema, db : Session = Depends(get_db)):
    created_task = models.TaskTable(**data.dict())
    db.add(created_task)
    db.commit()
    db.refresh(created_task)
    return {"data" : created_task}

@task.patch("/{id}", status_code = 200)
def upadate_task(id : int, data : TaskPatchSchema, db : Session = Depends(get_db)):
    task = db.get(models.TaskTable, id)
    if task is None:
        raise HTTPException(status_code = 404, detail = 'resource not found')
    if data.status is not None:
        task.status = data.status
    db.commit()
    db.refresh(task)
    return {"data" : task}

@task.delete("/{id}", status_code = 200)
def delete_task(id : int, db : Session = Depends(get_db)):
    task = db.get(models.TaskTable, id)
    if task is None:
        raise HTTPException(status_code = 404, detail = 'resource not found')
    db.delete(task)
    db.commit()
    return {"data" : "resource deleted successfully"}