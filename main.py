from fastapi import FastAPI

app = FastAPI()

@app.get("/")

def hello():
    return "Hello world"


@app.get("/about")

def about():
    return "I learning fastapi"