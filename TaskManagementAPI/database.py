from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy import 


SQLALCHEMY_DATABASE_URL = ""


engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = engine(autocommit = "False", autoflush = "False", bind = engine)

Base = declarative_base()
