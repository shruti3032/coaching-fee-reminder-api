from sqlalchemy import Column, Integer, String, Boolean
from .database import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    phone_number = Column(String, nullable=False)
    class_name = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
