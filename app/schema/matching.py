from datetime import datetime
from pydantic import BaseModel

class MatchRecommendationBase(BaseModel):
    student_id: int
    employer_id: int
    total_match_score: float
    skill_score: float
    location_score: float
    distance_km: float
    skill_gap_details: str
    explanation_text: str

class MatchRecommendationCreate(MatchRecommendationBase):
    pass

class MatchRecommendationUpdate(BaseModel):
    student_id: int | None = None
    employer_id: int | None = None
    total_match_score: float | None = None
    skill_score: float | None = None
    location_score: float | None = None
    distance_km: float | None = None
    skill_gap_details: str | None = None
    explanation_text: str | None = None

class MatchRecommendationResponse(MatchRecommendationBase):
    id: int
    computed_at: datetime

    class Config:
        from_attributes = True
