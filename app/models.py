from sqlalchemy import Column, Integer, String, Boolean, Date, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base
from sqlalchemy import DateTime
from datetime import datetime

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    phone_number = Column(String, nullable=False)
    class_name = Column(String)
    is_active = Column(Boolean, default=True)

    fees = relationship("Fee", back_populates="student")


class Fee(Base):
    __tablename__ = "fees"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    amount = Column(Integer, nullable=False)
    due_date = Column(Date, nullable=False)
    status = Column(String, default="PENDING")  # PENDING / PAID

    student = relationship("Student", back_populates="fees")

class ReminderLog(Base):
    __tablename__ = "reminder_logs"

    id = Column(Integer, primary_key=True, index=True)
    fee_id = Column(Integer, ForeignKey("fees.id"))
    sent_at = Column(DateTime, default=datetime.utcnow)
    channel = Column(String, default="CONSOLE")