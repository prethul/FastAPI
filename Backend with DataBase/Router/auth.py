from fastapi import FastAPI,APIRouter 
from pydantic import BaseModel
from models import Users
from fastapi.responses import JSONResponse
from passlib.context import CryptContext
from database import SessionLocal
from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import Depends
from fastapi.security import OAuth2PasswordRequestForm

router= APIRouter ()

bcrypt_context = CryptContext(schemes=['bcrypt'],deprecated = 'auto')

class CreateUsers(BaseModel):
    
    email : str
    username : str
    fristname : str
    lastname : str
    hash_password : str
    role : str

def authenticate_users(username, password , db):
    user = db.query(Users).filter(Users.username == username).first()
    
    if user is None:
        return False 
    if bcrypt_context.verify(password, user.hash_password):
        return True
    return False

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()      
db_dependency = Annotated[Session, Depends(get_db)]         

@router.post("/createusers")
def create_users(db : db_dependency,new_users = CreateUsers):
    users_model = Users(
        email = new_users.email,
        username = new_users.username,
        fristname = new_users.fristname,
        lastname = new_users.lastname,
        hass_password = bcrypt_context.hash(new_users.hash_password), 
        is_active = True,
        role = new_users.role
    )
    #db.add(users_model)
    #db.commit()
    
    return JSONRespone(status_code = 201, content = {'message' : 'Users created successfully'})

@router.post("/login")

def login_users(db : db_dependency, from_data : Annotated[OAuth2PasswordRequestForm, Depends()]):
    
    user = authenticate_users(from_data.username, from_data.password, db)
    
    if user ==  True:
        return "Authenticate User"
    else:
        return "Failed Authentication"
    
    