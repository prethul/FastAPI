
from fastapi import FastAPI , Depends, HTTPException 
from sqlalchemy.orm import Session
import models 
from models import Todos 
from typing import Annotated
from database import engine,SessionLocal
from pydantic import BaseModel, Field 
from fastapi.responses import JSONResponse

app = FastAPI()

class Todo(BaseModel):
    id : int
    title : str
    description : str = Field(max_length = 100)
    priority : int = Field(gt = 0, lt = 6)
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
    
#post method creation 
@app.post("/create")
def create_todos(db : db_dependency, new_todo = Todo):
    todo_model = Todos(**new_todo.model_dump())
    db.add(todo_model)
    db.commit()
    
    return JSONRespone(status_code = 201, content = {'message' : 'ToDo list create successfully'})

@app.get("/view/{todo_id}")
def read_specific_todos(db: db_dependency, todo_id : int):
    specific_todo =  db.query(Todos).filter(Todos.id == todo_id).first()
    
    if specific_todo is not None:
        return specific_todo 
    else :
        raise HTTPException(status_code = 404, detail= "Todo not found")
            