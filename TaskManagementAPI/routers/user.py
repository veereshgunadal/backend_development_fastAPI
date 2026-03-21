from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session


from models import UserTable, TaskTable
from database import SessionLocal,engine


user = APIRouter()

@user.get("/")
def root():
    return {"msg" : "user"}

@user.get("/{id}", status_code = 200)
def get_user(id : int, db : Session = Depends(get_db)):
    user =  db.get(models.UserTable, id)  
    if user is None:
        raise HTTPException(status_code = 404, detail = 'resource not found')
    return user

@user.post("", status_code = 201)
def create_user(data : UserPostSchema, db : Session = Depends(