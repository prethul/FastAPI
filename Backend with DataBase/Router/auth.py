from fastapi import FastAPI,APIRouter 
from pydantic import BaseModel

router= APIRouter ()

class Users(BaseModel):
    

@router.post("/createusers")
def create_users(db : db_dependency, new_todo = Todo):
    todo_model = Todos(**new_todo.model_dump())
    db.add(todo_model)
    db.commit()
    
    return JSONRespone(status_code = 201, content = {'message' : 'ToDo list create successfully'})