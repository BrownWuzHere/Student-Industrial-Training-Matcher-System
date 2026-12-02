from typing import Any, List
from sqlalchemy.orm import Session
from app.repository.notification_repository import notification_repository, NotificationRepository
from app.repository.user_repository import user_repository
from app.schema.notification import NotificationCreate, NotificationUpdate
from app.service.base_service import BaseService

class NotificationService(BaseService[NotificationRepository]):
    """Service layer managing business logic for User Notifications."""
    def __init__(self):
        super().__init__(notification_repository, entity_name="Notification")

    def insert(self, db: Session, data: NotificationCreate) -> Any:
        user = user_repository.get_by_id(db, data.user_id)
        if not user:
            raise ValueError(f"Recipient User ID {data.user_id} does not exist.")
        return self.repository.create(db, data)

    def mark_as_read(self, db: Session, id: int) -> Any:
        return self.update(db, id, NotificationUpdate(is_read=True))

    def get_user_notifications(self, db: Session, user_id: int, is_read: bool = None) -> List[Any]:
        user = user_repository.get_by_id(db, user_id)
        if not user:
            raise ValueError(f"User ID {user_id} does not exist.")
        return self.repository.get_user_notifications(db, user_id, is_read)

notification_service = NotificationService()
