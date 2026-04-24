from fastapi import FastAPI, Path, Query, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas
from database import engine, get_db

models.Base.metadata.create_all(bind=engine)  # creates tables if they don't exist

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/get-student/{student_id}", response_model=schemas.StudentResponse)
def get_student(
    student_id: int = Path(..., description="The id of the student", gt=0),
    db: Session = Depends(get_db)
):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@app.get("/get-by-name", response_model=schemas.StudentResponse)
def get_by_name(
    name: str = Query(..., description="The name of the student"),
    db: Session = Depends(get_db)
):
    student = db.query(models.Student).filter(models.Student.name == name).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@app.post("/create-student", response_model=schemas.StudentResponse)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    new_student = models.Student(**student.model_dump())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

@app.put("/update-student/{student_id}", response_model=schemas.StudentResponse)
def update_student(
    student_id: int,
    student: schemas.UpdateStudent,
    db: Session = Depends(get_db)
):
    existing = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not existing:
        raise HTTPException(status_code=404, detail="Student does not exist")
    
    for field, value in student.model_dump(exclude_none=True).items():
        setattr(existing, field, value)
    
    db.commit()
    db.refresh(existing)
    return existing

@app.delete("/delete-student/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully"}
        