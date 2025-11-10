# app/main.py
from typing import Optional

from contextlib import asynccontextmanager
from typing import List, Optional
from fastapi import FastAPI, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import engine, SessionLocal
from app.models import Base, AuthorDB, BookDB
from app.schemas import AuthorCreate, AuthorUpdate, AuthorRead, AuthorPatch, BookCreate, BookRead, BookUpdate, bookPatch

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup (dev/exam). Prefer Alembic in production.
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)

def get_db():
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except:
        db.rollback()
        raise
    finally:
        db.close()


# ---- Health ----
@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/authors", response_model=AuthorRead, status_code= status.HTTP_201_CREATED)
def add_author(payload:AuthorCreate, db:Session = Depends(get_db)):
    author = AuthorDB(**payload.model.dump())
    db.add(author)
    try:
        db.commit()
        db.refresh(author)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code= 409,detail = "Duplicate email")
    return author

@app.get("/api/authors", response_model= list[AuthorRead])
def list_authors(db:Session = Depends(get_db)):
    stmt = select(AuthorDB.order_by(AuthorDB.id))
    return list(db.execute(stmt).scalars())

@app.get("/api/authors/{id}", response_model=AuthorRead)
def get_author(id: int, db:Session = Depends(get_db)):
    author = db.get(AuthorDB, id)
    if not author:
        raise HTTPException(status_code=404,detail="Author not found")
    return author

@app.put("/api/authors/{id}", response_model=AuthorRead)
def update_author(id: int, payload:AuthorUpdate, db:Session = Depends(get_db)):
    author = db.get(AuthorDB, id)
    if not author:
        raise HTTPException(status_code=404,detail="Author not found")
    for key,value in payload.model_dump().items():
        setattr(author,key,value)
    try:
        db.commit()
        db.refresh(author)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code= 409,detail = "Duplicate email")
    return author

@app.patch("/api/authors/{id}", response_model=AuthorRead)
def patch_author(id: int, payload:AuthorPatch, db:Session = Depends(get_db)):
    author = db.get(AuthorDB, id)
    if not author:
        raise HTTPException(status_code=404,detail="Author not found")
    update_data= payload.model_dump(exclude_unset=True)
    for key,value in update_data.items():
        setattr(author,key,value)
    try:
        db.commit()
        db.refresh(author)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code= 409,detail = "Duplicate email")
    return author

@app.delete("/api/authors/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_author(id: int, db:Session=Depends(get_db)):
    author = db.get(AuthorDB, id)
    if not author:
        raise HTTPException(status_code=404,detail="Author not found")
    db.delete(author)
    db.commit



@app.post("/api/books", response_model=BookRead, status_code= status.HTTP_201_CREATED)
def add_book(payload:BookCreate, db:Session = Depends(get_db)):
    book = BookDB(**payload.model.dump())
    db.add(book)
    try:
        db.commit()
        db.refresh(book)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code= 422,detail = "Invalid fields")
    return book

@app.get("/api/books", response_model= list[BookRead])
def list_books(db:Session = Depends(get_db)):
    stmt = select(BookDB.order_by(BookDB.id))
    return list(db.execute(stmt).scalars())

@app.get("/api/books/{id}", response_model=BookRead)
def get_book(id: int, db:Session = Depends(get_db)):
    book = db.get(BookDB, id)
    if not book:
        raise HTTPException(status_code=404,detail="Book not found")
    return book
