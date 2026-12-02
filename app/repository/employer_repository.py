from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from app.model.employer import Employer
from app.repository.base import BaseRepository

class EmployerRepository(BaseRepository[Employer]):
    """Data extraction & persistence layer for Employer model."""
    def __init__(self):
        super().__init__(Employer)
        self.searchable_fields = [
            "company_name", "rc_number", "industry_sector", "city",
            "state", "opportunity_title", "opportunity_description", "required_skills"
        ]

    def get_by_user_id(self, db: Session, user_id: int) -> Optional[Employer]:
        return db.query(Employer).filter(Employer.user_id == user_id).first()

    def get_by_rc_number(self, db: Session, rc_number: str) -> Optional[Employer]:
        return db.query(Employer).filter(Employer.rc_number == rc_number).first()

    def search_employers(self, db: Session, query: str, limit: int = 50, offset: int = 0) -> Tuple[List[Employer], int]:
        return self.search(db, query, self.searchable_fields, limit, offset)

    def paginate_employers(self, db: Session, page: int = 1, page_size: int = 10, search: Optional[str] = None):
        return self.get_paginated(db, page, page_size, search, self.searchable_fields)

employer_repository = EmployerRepository()
