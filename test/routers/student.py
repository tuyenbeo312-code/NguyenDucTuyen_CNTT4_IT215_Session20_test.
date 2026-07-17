from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session
from database import get_db
from schemas.student import StudentCreate, StudentResponse
from services import student as student_service
from exception.response import create_response

router = APIRouter(prefix="/students", tags=["Students"])


@router.get("")
def get_students(request: Request, db: Session = Depends(get_db)):
    students = student_service.get_all(db)
    data_response = [StudentResponse.model_validate(s).model_dump() for s in students]

    return create_response(
        status_code=200,
        message="Lấy danh sách sinh viên thành công!",
        data=data_response,
        path=request.url.path,
    )


@router.post("")
def create_student(
    request: Request, student: StudentCreate, db: Session = Depends(get_db)
):
    new_student = student_service.create(db, student)

    data_response = StudentResponse.model_validate(new_student).model_dump()

    return create_response(
        status_code=201,
        message="Thêm mới sinh viên thành công!",
        data=data_response,
        path=request.url.path,
    )
