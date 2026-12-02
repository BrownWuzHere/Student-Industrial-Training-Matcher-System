from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from app.model.academic import Institution
from app.repository.base import BaseRepository

class InstitutionRepository(BaseRepository[Institution]):
    """Data extraction & persistence layer for Institution model."""
    def __init__(self):
        super().__init__(Institution)
        self.searchable_fields = ["name", "code", "state", "city", "departments_offered"]

    def get_by_code(self, db: Session, code: str) -> Optional[Institution]:
        return db.query(Institution).filter(Institution.code == code).first()

    def search_institutions(self, db: Session, query: str, limit: int = 50, offset: int = 0) -> Tuple[List[Institution], int]:
        return self.search(db, query, self.searchable_fields, limit, offset)

    def paginate_institutions(self, db: Session, page: int = 1, page_size: int = 10, search: Optional[str] = None):
        return self.get_paginated(db, page, page_size, search, self.searchable_fields)

institution_repository = InstitutionRepository()
