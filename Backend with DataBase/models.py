from database import Base
from sqlalchemy import Column,Integer, String, Boolean

class Todos(Base):
    
    __tablename__ = 'todos'
    
    id = Column(Integer,primary_key = True)
    title = Column(String)
    description = Column(String)
    priority = Column(Integer)
    completed = Column(Boolean, default = False)
    
class Users(Base):
    
    __tablename__ = 'users'
    
    id = Column(Integer,primary_key = True)
    email = Column(String,unique = True)
    username = Column(String,unique = True)
    fristname = Column(Integer)
    lastname = Column(Boolean)
    hash_password = Column(String)
    is_active = Column(bool,default = True)
    role = Column(String)    