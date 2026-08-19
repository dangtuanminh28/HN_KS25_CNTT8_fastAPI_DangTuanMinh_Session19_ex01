from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
DB_URL = "mysql+pymysql://root:cellfite90@localhost:3306/session19_db"

engine = create_engine(DB_URL)
SessionLocal = sessionmaker(autocommit= False, autoflush= False, bind=engine)
Base = declarative_base()

def get_db() :
    db = SessionLocal()
    try :
        yield db
    finally :
        db.close()