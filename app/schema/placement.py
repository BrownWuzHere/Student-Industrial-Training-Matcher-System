from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel

class PlacementBase(BaseModel):
    student_id: int
    employer_id: int
    coordinator_id: int
    academic_supervisor_id: Optional[int] = None
    industry_supervisor_id: Optional[int] = None
    application_status: str = "APPLIED"
    start_date: date
    end_date: date
    coordinator_approval_status: str = "PENDING"
    placement_status: str = "PENDING"
    logbook_summary: Optional[str] = None
    industry_supervisor_feedback: Optional[str] = None
    academic_supervisor_comment: Optional[str] = None
    evaluation_score: Optional[int] = None
    supervisor_remarks: Optional[str] = None

class PlacementCreate(PlacementBase):
    pass

class PlacementUpdate(BaseModel):
    student_id: Optional[int] = None
    employer_id: Optional[int] = None
    coordinator_id: Optional[int] = None
    academic_supervisor_id: Optional[int] = None
    industry_supervisor_id: Optional[int] = None
    application_status: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    coordinator_approval_status: Optional[str] = None
    placement_status: Optional[str] = None
    logbook_summary: Optional[str] = None
    industry_supervisor_feedback: Optional[str] = None
    academic_supervisor_comment: Optional[str] = None
    evaluation_score: Optional[int] = None
    supervisor_remarks: Optional[str] = None

class PlacementResponse(PlacementBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
