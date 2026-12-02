from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from app.model.audit import AuditLog
from app.repository.base import BaseRepository

class AuditLogRepository(BaseRepository[AuditLog]):
    """Data extraction & persistence layer for AuditLog model."""
    def __init__(self):
        super().__init__(AuditLog)
        self.searchable_fields = ["action", "entity_name", "entity_id", "old_values", "new_values", "ip_address", "user_agent"]

    def search_logs(self, db: Session, query: str, limit: int = 50, offset: int = 0) -> Tuple[List[AuditLog], int]:
        return self.search(db, query, self.searchable_fields, limit, offset)

    def paginate_logs(self, db: Session, page: int = 1, page_size: int = 10, search: Optional[str] = None):
        return self.get_paginated(db, page, page_size, search, self.searchable_fields)

audit_log_repository = AuditLogRepository()
