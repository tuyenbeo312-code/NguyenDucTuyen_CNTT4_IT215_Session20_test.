from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from database import engine, Base
from routers import student
from exception.handlers import CustomException
from exception.response import create_response
from models import classrooms, students

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Management API - Advanced Architecture")


@app.exception_handler(CustomException)
async def custom_exception_handler(request: Request, exc: CustomException):
    return create_response(
        status_code=exc.status_code,
        message=exc.message,
        error=exc.error_code,
        path=request.url.path,
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return create_response(
        status_code=422,
        message="Dữ liệu đầu vào không hợp lệ",
        error="ERR-VALIDATION",
        data=exc.errors(),
        path=request.url.path,
    )


app.include_router(student.router)
