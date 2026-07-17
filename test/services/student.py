from sqlalchemy.orm import Session
from models.students import Student
from models.classrooms import Classroom
from schemas.student import StudentCreate
from exception.handlers import CustomException


def get_all(db: Session):
    return db.query(Student).all()


def create(db: Session, student_data: StudentCreate):

    classroom = (
        db.query(Classroom).filter(Classroom.id == student_data.class_id).first()
    )

    if classroom is None:
        raise CustomException(
            status_code=404,
            message="Không tìm thấy lớp học!",
            error_code="ERR-CLASS-01",
        )

    existing_student = (
        db.query(Student)
        .filter(Student.student_code == student_data.student_code)
        .first()
    )

    if existing_student:
        raise CustomException(
            status_code=400,
            message="Mã sinh viên đã tồn tại!",
            error_code="ERR-STUDENT-01",
        )

    new_student = Student(
        student_code=student_data.student_code,
        full_name=student_data.full_name,
        email=student_data.email,
        class_id=student_data.class_id,
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student
