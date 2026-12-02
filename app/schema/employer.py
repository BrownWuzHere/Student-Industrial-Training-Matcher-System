from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class EmployerBase(BaseModel):
    user_id: int
    company_name: str
    rc_number: Optional[str] = None
    industry_sector: str
    address: str
    city: str
    state: str
    latitude: float
    longitude: float
    website: Optional[str] = None
    contact_phone: str
    opportunity_title: Optional[str] = None
    opportunity_description: Optional[str] = None
    required_skills: Optional[str] = None
    slots_available: int = 1
    stipend_amount: float = 0.0
    work_mode: str = "ONSITE"
    duration_weeks: int = 24
    verification_status: str = "PENDING"
    verified_at: Optional[datetime] = None
    verified_by_user_id: Optional[int] = None

class EmployerCreate(EmployerBase):
    pass

class EmployerUpdate(BaseModel):
    user_id: Optional[int] = None
    company_name: Optional[str] = None
    rc_number: Optional[str] = None
    industry_sector: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    website: Optional[str] = None
    contact_phone: Optional[str] = None
    opportunity_title: Optional[str] = None
    opportunity_description: Optional[str] = None
    required_skills: Optional[str] = None
    slots_available: Optional[int] = None
    stipend_amount: Optional[float] = None
    work_mode: Optional[str] = None
    duration_weeks: Optional[int] = None
    verification_status: Optional[str] = None
    verified_at: Optional[datetime] = None
    verified_by_user_id: Optional[int] = None

class EmployerResponse(EmployerBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
