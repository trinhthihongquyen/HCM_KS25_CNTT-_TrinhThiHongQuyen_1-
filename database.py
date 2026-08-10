from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = 'mysql+pymysql://root:123456@localhost:3306/hotel_db'
engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit= False,
    autoflush= False,
    bind= engine
)

class Base(DeclarativeBase):
    pass

def get_db():
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()