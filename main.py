<<<<<<< HEAD
from fastapi import FastAPI , Depends, HTTPException 
from sqlalchemy.orm import Session
import models 
from models import Todos 
from typing import Annotated
from database import engine,SessionLocal
from pydantic import BaseModel, Field 

app = FastAPI()

class Todo(BaseModel):
    id : int
    title : str
    description : str
    priority : int
    completed : bool

models.Base.metadata.create_all(bind = engine)

# Load the Database 
def get_db():
    db = SessionLocal()
    
    try:
        yield db 
        
    finally: db.close ()
    
db_dependency = Annotated[Session,Depends(get_db)]    
    
@app.get("/")
def read_todos(db : db_dependency):
      return db.query(Todos).all()
  
@app.get("/view/{todo_id}")
def read_specific_todos(db: db_dependency, todo_id : int):
    specific_todo =  db.query(Todos).filter(Todos.id == todo_id).first()
    
    if specific_todo is not None:
        return specific_todo 
    else :
        raise HTTPException(status_code = 404, detail= "Todo not found")
    
    
    
=======
from fastapi import FastAPI

app = FastAPI()

@app.get("/")

def hello():
    return "Hello world"


@app.get("/about")

def about():
    return "I learning fastapi"
>>>>>>> d4d6d21d0e7fc9bf0998258d1d95311299247096
