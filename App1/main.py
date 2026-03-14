from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {'msg':'homepage'}

@app.get("/get")
def getapi():
    return {'msg': 'get', 'method':'get'}

@app.post("/post")
def postapi():
    return {'msg': 'post', 'method':'post'}