from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel

class StudentBase(BaseModel):
    user_id: int
    matric_number: str
    institution_id: int
    department_name: str
    current_level: int
    cgpa: Optional[float] = None
    skills: Optional[str] = None
    proficiency_summary: Optional[str] = None
    preferred_location: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    cv_file_url: Optional[str] = None
    availability_start: date
    availability_end: date

class StudentCreate(StudentBase):
    pass

class StudentUpdate(BaseModel):
    user_id: Optional[int] = None
    matric_number: Optional[str] = None
    institution_id: Optional[int] = None
    department_name: Optional[str] = None
    current_level: Optional[int] = None
    cgpa: Optional[float] = None
    skills: Optional[str] = None
    proficiency_summary: Optional[str] = None
    preferred_location: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    cv_file_url: Optional[str] = None
    availability_start: Optional[date] = None
    availability_end: Optional[date] = None

class StudentResponse(StudentBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
