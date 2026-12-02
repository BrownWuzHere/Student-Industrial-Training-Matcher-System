from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from app.model.placement import Placement
from app.repository.base import BaseRepository

class PlacementRepository(BaseRepository[Placement]):
    """Data extraction & persistence layer for Placement model."""
    def __init__(self):
        super().__init__(Placement)
        self.searchable_fields = [
            "application_status", "coordinator_approval_status", "placement_status",
            "logbook_summary", "industry_supervisor_feedback", "academic_supervisor_comment",
            "supervisor_remarks"
        ]

    def get_by_student_and_employer(self, db: Session, student_id: int, employer_id: int) -> Optional[Placement]:
        return db.query(Placement).filter(
            Placement.student_id == student_id,
            Placement.employer_id == employer_id
        ).first()

    def search_placements(self, db: Session, query: str, limit: int = 50, offset: int = 0) -> Tuple[List[Placement], int]:
        return self.search(db, query, self.searchable_fields, limit, offset)

    def paginate_placements(self, db: Session, page: int = 1, page_size: int = 10, search: Optional[str] = None):
        return self.get_paginated(db, page, page_size, search, self.searchable_fields)

placement_repository = PlacementRepository()
