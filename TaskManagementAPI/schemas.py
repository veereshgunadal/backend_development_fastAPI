from pydantic import BaseModel
from typing import Optional

class UserPostSchema(BaseModel):
    id : int
    username : str
    email : Optional[str] = None
    password : str

class UserPatchSchema(BaseModel):
    username : Optional[str] = None
    email : Optional[str] = None
    password : Optional[str] = None

class TaskPostSchema(BaseModel):
    id : int
    name : str
    description : str
    status : str
    priority : str
    userid : int

class TaskPatchSchema(BaseModel):
    name : Optional[str] = None
    description : Optional[str] = None
    status : Optional[str] = None
    priority : Optional[str] = None
    userid : Optional[int] = None