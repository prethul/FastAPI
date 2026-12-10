from fastapi import FastAPI , Depends
from sqlalchemy.orm import Session
import models 
from models import Todos 
from typing import Annotated
from database import engine,SessionLocal

app = FastAPI()

models.Base.metadata.create_all(bind = engine)

# Load the Database 
def get_db():
    db = SessionLocal()
    
    try:
        yield db 
        
    finally: db.close ()
    
@app.get("/")
def read_todos(db : Annotated[Session,Depends(get_db)]):
       db.query(Todos).all()
    
    
    