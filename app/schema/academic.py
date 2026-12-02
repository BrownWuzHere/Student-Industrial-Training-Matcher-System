from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class InstitutionBase(BaseModel):
    name: str
    code: str
    state: str
    city: str
    departments_offered: Optional[str] = None

class InstitutionCreate(InstitutionBase):
    pass

class InstitutionUpdate(BaseModel):
    name: Optional[str] = None
    code: Optional[str] = None
    state: Optional[str] = None
    city: Optional[str] = None
    departments_offered: Optional[str] = None

class InstitutionResponse(InstitutionBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
