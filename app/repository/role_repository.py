from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from app.model.role import Role
from app.repository.base import BaseRepository

class RoleRepository(BaseRepository[Role]):
    """Data extraction & persistence layer for Role model."""
    def __init__(self):
        super().__init__(Role)
        self.searchable_fields = ["name", "description", "permissions_summary"]

    def get_by_name(self, db: Session, name: str) -> Optional[Role]:
        return db.query(Role).filter(Role.name == name).first()

    def search_roles(self, db: Session, query: str, limit: int = 50, offset: int = 0) -> Tuple[List[Role], int]:
        return self.search(db, query, self.searchable_fields, limit, offset)

    def paginate_roles(self, db: Session, page: int = 1, page_size: int = 10, search: Optional[str] = None):
        return self.get_paginated(db, page, page_size, search, self.searchable_fields)

role_repository = RoleRepository()
