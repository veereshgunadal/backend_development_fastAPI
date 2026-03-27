from fastapi import FastAPI

from routers.user import user
from routers.task import task

import models
from database import engine


app = FastAPI()

app.include_router(user, prefix = "/users")
app.include_router(task, prefix = "/tasks")

models.Base.metadata.create_all(bind = engine)

@app.get("/")
def root():
    return {"msg" : "homepage"}