from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import AIHistory, Student
from app.schemas import StudentCreate, StudentUpdate


def get_student(db: Session, student_id: int) -> Student | None:
    return db.get(Student, student_id)


def get_student_by_email(db: Session, email: str) -> Student | None:
    stmt = select(Student).where(Student.email == email)
    return db.scalar(stmt)


def get_students(db: Session) -> list[Student]:
    stmt = select(Student).order_by(Student.id)
    return list(db.scalars(stmt).all())


def create_student(db: Session, student: StudentCreate) -> Student:
    db_student = Student(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


def update_student(db: Session, db_student: Student, student: StudentUpdate) -> Student:
    for field, value in student.model_dump().items():
        setattr(db_student, field, value)
    db.commit()
    db.refresh(db_student)
    return db_student


def delete_student(db: Session, db_student: Student) -> None:
    db.delete(db_student)
    db.commit()


def create_ai_history(db: Session, question: str, answer: str, model: str) -> AIHistory:
    entry = AIHistory(question=question, answer=answer, model=model)
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return entry


def get_ai_history(db: Session) -> list[AIHistory]:
    stmt = select(AIHistory).order_by(AIHistory.id.desc())
    return list(db.scalars(stmt).all())
