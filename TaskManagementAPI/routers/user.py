from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from schemas import UserPostSchema, UserPatchSchema
import models
from database import SessionLocal,engine


user = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@user.get("/")
def root():
    return {"msg" : "user"}

@user.get("/{id}", status_code = 200)
def get_user(id : int, db : Session = Depends(get_db)):
    user =  db.get(models.UserTable, id)  
    if user is None:
        raise HTTPException(status_code = 404, detail = 'resource not found')
    return user

@user.post("/", status_code = 201)
def create_user(data : UserPostSchema, db : Session = Depends(get_db)):
    created_user = models.UserTable(**data.dict())
    db.add(created_user)
    db.commit()
    db.refresh(created_user)
    return {"data": created_user}

@user.patch("/{id}", status_code = 200)
def update_password(id : int, data :UserPatchSchema, db : Session = Depends(get_db)):
    user = db.get(models.UserTable, id)
    if user is None:
        raise HTTPException(status_code = 404, detail = 'resource not found')
    if data.password is not None:
        user.password = data.password
    db.commit()
    db.refresh(user)
    return {"data" : user}

@user.delete("/{id}", status_code = 200)
def delete_user(id : int, db : Session = Depends(get_db)):
    user = db.get(models.UserTable, id)
    if user is None:
        raise HTTPException(status_code = 404, detail = 'resource not found')
    db.delete(user)
    db.commit()
    return {"msg" : "resource deleted"}