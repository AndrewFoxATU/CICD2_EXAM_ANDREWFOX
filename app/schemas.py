from typing import Annotated, Optional
from pydantic import BaseModel, EmailStr, Field, StringConstraints, ConfigDict

class AuthorCreate(BaseModel):
    name : Annotated[str,StringConstraints(min_length= 1, max_length=100)]
    email : EmailStr
    year_started : Annotated[int,Field(ge= 1900, le=2100)]

class AuthorUpdate(BaseModel):
    name : Annotated[str,StringConstraints(min_length= 1, max_length=100)]
    email : EmailStr
    year_started : Annotated[int,Field(ge= 1900, le=2100)]

class AuthorPatch(BaseModel):
    name : Optional[Annotated[str,StringConstraints(min_length= 1, max_length=100)]] = None
    email : Optional[EmailStr] = None
    year_started : Optional[Annotated[int,Field(ge= 1900, le=2100)]] = None

class AuthorRead(BaseModel):
    id : int
    name : Annotated[str,StringConstraints(min_length= 1, max_length=100)]
    email : EmailStr
    year_started : Annotated[int,Field(ge= 1900, le=2100)]



class BookCreate(BaseModel):
    title : Annotated[str,StringConstraints(min_length= 1, max_length=255)]
    pages : Annotated[str,StringConstraints(min_length= 1, max_length=10000)]

class BookUpdate(BaseModel):
    title : Annotated[str,StringConstraints(min_length= 1, max_length=255)]
    pages : Annotated[str,StringConstraints(min_length= 1, max_length=10000)]

class bookPatch(BaseModel):
    title : Annotated[str,StringConstraints(min_length= 1, max_length=255)]
    pages : Annotated[str,StringConstraints(min_length= 1, max_length=10000)]

class BookRead(BaseModel):
    id : int
    title : Annotated[str,StringConstraints(min_length= 1, max_length=255)]
    pages : Annotated[str,StringConstraints(min_length= 1, max_length=10000)]

class Config :
    orm_mode = True