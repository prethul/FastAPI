from fastapi import FastAPI,APIRouter 
from pydantic import BaseModel
from models import Users
router= APIRouter ()

class CreateUsers(BaseModel):
    
    email : str
    username : str
    fristname : str
    lastname : str
    hash_password : str
    role : str

@router.post("/createusers")
def create_users(db : db_dependency, new_users = CreateUsers):
    users_model = Users(**new_users.model_dump())
    db.add(users_model)
    db.commit()
    
    return JSONRespone(status_code = 201, content = {'message' : 'ToDo list create successfully'})