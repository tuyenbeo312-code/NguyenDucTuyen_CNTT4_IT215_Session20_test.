from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base

class Classroom(Base):
    __tablename__ = "classrooms"
    
    id = Column(Integer, primary_key=True, index=True)
    class_code = Column(String(50), unique=True, index=True)
    class_name = Column(String(100))
    
    students = relationship("Student", back_populates="classroom")