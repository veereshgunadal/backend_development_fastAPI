from fastpi import FastAPI

from routers import user
from routers import task


app = FastAPI()

app.include(user, prefix = "/users")
app.include(task, prefix = "/tasks")

@app.get("/")
def root():
    return {"msg" : "homepage"}