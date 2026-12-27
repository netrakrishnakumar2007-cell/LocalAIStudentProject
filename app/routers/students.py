from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.schemas import StudentCreate, StudentResponse, StudentUpdate

router = APIRouter(prefix="/students", tags=["students"])


@router.post("", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate, db: Session = Depends(get_db)) -> StudentResponse:
    if crud.get_student_by_email(db, student.email) is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A student with this email already exists.",
        )
    try:
        return crud.create_student(db, student)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A student with this email already exists.",
        )


@router.get("", response_model=list[StudentResponse])
def list_students(db: Session = Depends(get_db)) -> list[StudentResponse]:
    return crud.get_students(db)


@router.get("/{id}", response_model=StudentResponse)
def get_student(id: int, db: Session = Depends(get_db)) -> StudentResponse:
    db_student = crud.get_student(db, id)
    if db_student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found.",
        )
    return db_student


@router.put("/{id}", response_model=StudentResponse)
def update_student(id: int, student: StudentUpdate, db: Session = Depends(get_db)) -> StudentResponse:
    db_student = crud.get_student(db, id)
    if db_student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found.",
        )
    existing = crud.get_student_by_email(db, student.email)
    if existing is not None and existing.id != id:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A student with this email already exists.",
        )
    try:
        return crud.update_student(db, db_student, student)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A student with this email already exists.",
        )


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(id: int, db: Session = Depends(get_db)) -> Response:
    db_student = crud.get_student(db, id)
    if db_student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found.",
        )
    crud.delete_student(db, db_student)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
