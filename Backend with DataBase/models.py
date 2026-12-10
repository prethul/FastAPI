from database import Base
from sqlalchemy import Column,Integer, String, Boolean

class Todos(Base):
    
    __tablename__ = 'todos'
    
    id = Column(Integer)
    title = Column(String)
    description = Column(String)