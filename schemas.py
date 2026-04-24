from pydantic import BaseModel
from typing import Optional

class StudentCreate(BaseModel):
    name: str
    age: int
    year: str

class UpdateStudent(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    year: Optional[str] = None

class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    year: str

    class Config:
        from_attributes = True  # allows SQLAlchemy model → Pydantic conversion