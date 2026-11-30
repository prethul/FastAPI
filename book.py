from fastapi import FastAPI,Path,HTTPException,Query, Body
import json

app = FastAPI()

@app.get("/")
def home():
    return "Book Library API"
