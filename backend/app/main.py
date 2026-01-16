from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from . import models, database, schemas, utils, auth

# This line tells SQLAlchemy to create the tables in the DB if they don't exist
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="EFxTalent")

app.include_router(auth.router)

@app.post("/register", response_model=schemas.UserResponse)
def register_user(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed_password = utils.get_password_hash(user.password)
    new_user = models.User(email=user.email, hashed_password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.get("/")
def read_root():
    return {"status": "EFxTalent API is running"}

@app.get("/health")
def health_check(db: Session = Depends(database.get_db)):
    # We add a simple query to verify the DB connection is actually working
    try:
        # Just check if we can access the users table
        db.query(models.User).first()
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}