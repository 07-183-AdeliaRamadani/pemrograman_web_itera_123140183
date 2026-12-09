from sqlalchemy import Boolean, Column, Date, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from .base import BaseModel


class Assignment(BaseModel):
    __tablename__ = "assignments"

    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False, index=True)
    title = Column(String(150), nullable=False)
    due_date = Column(Date, nullable=True)
    is_done = Column(Boolean, nullable=False, default=False)
    is_active = Column(Boolean, nullable=False, default=True)
    course = relationship("Course", back_populates="assignments")
