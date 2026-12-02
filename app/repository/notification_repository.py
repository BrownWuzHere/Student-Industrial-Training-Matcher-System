from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from app.model.notification import Notification
from app.repository.base import BaseRepository

class NotificationRepository(BaseRepository[Notification]):
    """Data extraction & persistence layer for Notification model."""
    def __init__(self):
        super().__init__(Notification)
        self.searchable_fields = ["title", "message", "notification_type"]

    def get_user_notifications(self, db: Session, user_id: int, is_read: Optional[bool] = None) -> List[Notification]:
        query = db.query(Notification).filter(Notification.user_id == user_id)
        if is_read is not None:
            query = query.filter(Notification.is_read == is_read)
        return query.order_by(Notification.created_at.desc()).all()

    def search_notifications(self, db: Session, query: str, limit: int = 50, offset: int = 0) -> Tuple[List[Notification], int]:
        return self.search(db, query, self.searchable_fields, limit, offset)

    def paginate_notifications(self, db: Session, page: int = 1, page_size: int = 10, search: Optional[str] = None):
        return self.get_paginated(db, page, page_size, search, self.searchable_fields)

notification_repository = NotificationRepository()
