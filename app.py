from fastapi import FastAPI, Depends, HTTPException, status
from db import SessionLocal, engine
import schemas
from sqlalchemy.orm import Session
import models


models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close() 

@app.get("/users")
def get_all_users(db: Session = Depends(get_db)):
    users = db.query(models.Users).all()
    
    if len(users) <= 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No User Found"
        )
    else:
        return users
    
@app.post("/register")
def register(user: schemas.Users, db: Session = Depends(get_db)):
    new_user = models.Users(username= user.username, password= user.password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User Added Successfully", "user_id": new_user.id}

@app.post("/login")
def login(user: schemas.Users, db: Session = Depends(get_db)):
    # Look up user in the database
    db_user = db.query(models.Users).filter(models.Users.username == user.username).first()

    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    if db_user.password != user.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid password"
        )

    return {"message": f"Welcome {db_user.username}!"}