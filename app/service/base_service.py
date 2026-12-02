from typing import Generic, TypeVar, Optional, List, Tuple, Any
from sqlalchemy.orm import Session
from app.repository.base import BaseRepository

RepoType = TypeVar("RepoType", bound=BaseRepository)

class BaseService(Generic[RepoType]):
    """
    Base Service layer executing business rules and orchestrating data persistence.
    Strictly decoupled from SQLAlchemy Model entities (interacts only via Repository).
    """
    def __init__(self, repository: RepoType, entity_name: str = "Record"):
        self.repository = repository
        self.entity_name = entity_name

    def insert(self, db: Session, data: Any) -> Any:
        """Execute insert business logic."""
        return self.repository.create(db, data)

    def get_by_id(self, db: Session, id: Any) -> Any:
        """Fetch record by ID with validation."""
        record = self.repository.get_by_id(db, id)
        if not record:
            raise ValueError(f"{self.entity_name} with ID {id} was not found.")
        return record

    def update(self, db: Session, id: Any, data: Any) -> Any:
        """Execute update business logic after verifying existence."""
        existing = self.repository.get_by_id(db, id)
        if not existing:
            raise ValueError(f"Cannot update: {self.entity_name} with ID {id} does not exist.")
        updated = self.repository.update(db, id, data)
        return updated

    def delete(self, db: Session, id: Any) -> bool:
        """Execute single-record deletion business logic."""
        existing = self.repository.get_by_id(db, id)
        if not existing:
            raise ValueError(f"Cannot delete: {self.entity_name} with ID {id} does not exist.")
        return self.repository.delete(db, id)

    def delete_all(self, db: Session) -> int:
        """Execute bulk deletion business logic. Returns total purged records count."""
        deleted_count = self.repository.delete_all(db)
        return deleted_count

    def search_realtime(
        self,
        db: Session,
        query: str,
        limit: int = 50,
        offset: int = 0
    ) -> Tuple[List[Any], int]:
        """Execute real-time text search across indexed fields."""
        query_str = (query or "").strip()
        return self.repository.search(db, query_str, self.repository.searchable_fields, limit=limit, offset=offset)

    def get_paginated(
        self,
        db: Session,
        page: int = 1,
        page_size: int = 10,
        search: Optional[str] = None
    ) -> Tuple[List[Any], int, int]:
        """Execute paginated data retrieval with search filtering to optimize page load."""
        return self.repository.get_paginated(
            db=db,
            page=page,
            page_size=page_size,
            search_query=search,
            search_fields=self.repository.searchable_fields
        )
