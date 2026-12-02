from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from app.model.matching import MatchRecommendation
from app.repository.base import BaseRepository

class MatchRecommendationRepository(BaseRepository[MatchRecommendation]):
    """Data extraction & persistence layer for MatchRecommendation model."""
    def __init__(self):
        super().__init__(MatchRecommendation)
        self.searchable_fields = ["explanation_text", "skill_gap_details"]

    def get_by_student_and_employer(self, db: Session, student_id: int, employer_id: int) -> Optional[MatchRecommendation]:
        return db.query(MatchRecommendation).filter(
            MatchRecommendation.student_id == student_id,
            MatchRecommendation.employer_id == employer_id
        ).first()

    def search_recommendations(self, db: Session, query: str, limit: int = 50, offset: int = 0) -> Tuple[List[MatchRecommendation], int]:
        return self.search(db, query, self.searchable_fields, limit, offset)

    def paginate_recommendations(self, db: Session, page: int = 1, page_size: int = 10, search: Optional[str] = None):
        return self.get_paginated(db, page, page_size, search, self.searchable_fields)

match_recommendation_repository = MatchRecommendationRepository()
