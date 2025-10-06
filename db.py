from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://root:1234@localhost:5432/Login"

engine = create_engine(db_url)

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)