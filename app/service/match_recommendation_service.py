from typing import Any
from sqlalchemy.orm import Session
from app.repository.match_recommendation_repository import match_recommendation_repository, MatchRecommendationRepository
from app.repository.student_repository import student_repository
from app.repository.employer_repository import employer_repository
from app.schema.matching import MatchRecommendationCreate, MatchRecommendationUpdate
from app.service.base_service import BaseService

class MatchRecommendationService(BaseService[MatchRecommendationRepository]):
    """Service layer managing business logic for Algorithmic Match recommendations."""
    def __init__(self):
        super().__init__(match_recommendation_repository, entity_name="MatchRecommendation")

    def insert(self, db: Session, data: MatchRecommendationCreate) -> Any:
        student = student_repository.get_by_id(db, data.student_id)
        if not student:
            raise ValueError(f"Student ID {data.student_id} does not exist.")

        employer = employer_repository.get_by_id(db, data.employer_id)
        if not employer:
            raise ValueError(f"Employer ID {data.employer_id} does not exist.")

        existing = self.repository.get_by_student_and_employer(db, data.student_id, data.employer_id)
        if existing:
            raise ValueError(f"Match recommendation already computed for Student {data.student_id} and Employer {data.employer_id}.")

        if not (0.0 <= data.total_match_score <= 100.0):
            raise ValueError("total_match_score must be between 0.0 and 100.0 percentage.")

        return self.repository.create(db, data)

    def update(self, db: Session, id: int, data: MatchRecommendationUpdate) -> Any:
        self.get_by_id(db, id)
        update_data = data.dict(exclude_unset=True)
        if "total_match_score" in update_data and update_data["total_match_score"] is not None:
            score = update_data["total_match_score"]
            if not (0.0 <= score <= 100.0):
                raise ValueError("total_match_score must be between 0.0 and 100.0.")

        return self.repository.update(db, id, update_data)

match_recommendation_service = MatchRecommendationService()
