from pydantic import BaseModel
from datetime import date


class StudentCreate(BaseModel):
    name: str
    phone_number: str
    class_name: str | None = None


class StudentResponse(BaseModel):
    id: int
    name: str
    phone_number: str
    class_name: str | None
    is_active: bool

    class Config:
        from_attributes = True  # ✅ Pydantic v2 fix

class FeeCreate(BaseModel):
    student_id: int
    amount: int
    due_date: date


class FeeResponse(BaseModel):
    id: int
    student_id: int
    amount: int
    due_date: date
    status: str

    class Config:
        from_attributes = True