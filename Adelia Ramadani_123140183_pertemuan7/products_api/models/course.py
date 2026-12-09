from sqlalchemy import Boolean, CheckConstraint, Column, Integer, String
from sqlalchemy.orm import relationship

from .base import BaseModel


class Course(BaseModel):
    __tablename__ = "courses"
    __table_args__ = (CheckConstraint("semester > 0", name="semester_positive"),)

    code = Column(String(20), nullable=False, unique=True)
    name = Column(String(100), nullable=False)
    semester = Column(Integer, nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)
    assignments = relationship("Assignment", back_populates="course")
