from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
sqlite_file_name="test.db"
SQLAlchemy=f'sqlite:///{sqlite_file_name}'
connect_args = {"check_same_thread": False}
engine = create_engine(SQLAlchemy, connect_args=connect_args)

Session = sessionmaker(bind=engine)

Base=declarative_base()

def get_db():
    db=Session()
    try:
        yield db
    finally: 
        db.close()

