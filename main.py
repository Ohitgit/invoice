from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import database, models, schemas, crud

models.Base.metadata.create_all(bind=database.engine)  # Optional, Alembic will handle migrations

app = FastAPI()

@app.post("/users/", response_model=schemas.UserRead)
def create_user(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    db_user = crud.create_user(db, user)
    return db_user

@app.get("/users/", response_model=list[schemas.UserRead])
def read_users( db: Session = Depends(database.get_db)):
    return crud.get_users(db)

@app.get("/users/{user_id}", response_model=schemas.UserRead)
def read_user(user_id: int, db: Session = Depends(database.get_db)):
    db_user = crud.get_user(db, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(database.get_db)):
    user = crud.delete_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted"}


@app.post("/grncreate/", response_model=schemas.InvoiceItemOut)
def create_grn(grn: schemas.InvoiceItemCreate, db: Session = Depends(database.get_db)):
    db_user = crud.create_grn(db, grn)
    return db_user

@app.get("/grnview/", response_model=list[schemas.InvoiceItemOut])
def read_users( db: Session = Depends(database.get_db)):
    return crud.get_grn(db)