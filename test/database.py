from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DB_URL = "mysql+pymysql://root:tuyen111273@localhost:3306/student_class"

engine = create_engine(DB_URL)

SessionLocal = sessionmaker(
    autoflush=False, autocommit=False, bind=engine, expire_on_commit=False
)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db

    finally:
        db.close()
