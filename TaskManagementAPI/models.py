from sqlalchemy import Integer, String, Column
from database import Base

class UserTable(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key = True, nullable = False)
    username = Column(String, nullable = False)
    email = Column(String, nullable = False)
    password = Column(String)

class TaskTable(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key = True, nullable = False)
    name = Column(String, nullable = False)
    description = Column(String, nullable = False)
    status = Column(String, nullable = False)
    priority = Column(String, nullable = False)
    userid = Column(Integer, nullable = False)
   