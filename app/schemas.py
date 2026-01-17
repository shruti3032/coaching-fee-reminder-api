from pydantic import BaseModel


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
