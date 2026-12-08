from datetime import date, datetime
from pydantic import BaseModel, EmailStr, Field, ConfigDict

class RegisterIn(BaseModel):
    full_name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    phone: str | None = None
    qualification: str | None = None
    college_name: str | None = None
    graduation_year: int | None = Field(default=None, ge=1950, le=2100)

class LoginIn(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    role: str
    phone: str | None = None
    qualification: str | None = None
    college_name: str | None = None
    model_config = ConfigDict(from_attributes=True)

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut

class DomainIn(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    description: str | None = None

class DomainOut(BaseModel):
    id: int
    name: str
    description: str | None
    is_active: bool
    model_config = ConfigDict(from_attributes=True)

class CourseIn(BaseModel):
    domain_id: int
    name: str
    description: str | None = None
    duration: str | None = None

class CourseOut(BaseModel):
    id: int
    domain_id: int
    name: str
    description: str | None
    duration: str | None
    is_active: bool
    model_config = ConfigDict(from_attributes=True)

class TrainerIn(BaseModel):
    full_name: str
    email: EmailStr | None = None
    expertise: str | None = None

class BatchIn(BaseModel):
    course_id: int
    trainer_id: int | None = None
    batch_name: str
    start_date: date
    schedule: str
    mode: str = "online"
    capacity: int = Field(default=30, ge=1, le=500)

class BatchOut(BaseModel):
    id: int
    course_id: int
    trainer_id: int | None
    batch_name: str
    start_date: date
    schedule: str
    mode: str
    capacity: int
    is_registration_open: bool
    course_name: str | None = None

class EnrollmentIn(BaseModel):
    batch_id: int

class EnrollmentStatusIn(BaseModel):
    status: str

class EnrollmentOut(BaseModel):
    id: int
    student_id: int
    batch_id: int
    status: str
    enrolled_at: datetime
    student_name: str | None = None
    student_email: str | None = None
    batch_name: str | None = None
