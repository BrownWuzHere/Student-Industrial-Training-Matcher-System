from typing import List, Any
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.service.notification_service import notification_service, NotificationService
from app.controller.base_controller import BaseController

class NotificationController(BaseController[NotificationService]):
    """Controller processing incoming HTTP calls for Notifications."""
    def __init__(self):
        super().__init__(notification_service, resource_name="Notification")

    def get_user_notifications(self, db: Session, user_id: int, is_read: bool = None) -> List[Any]:
        try:
            return self.service.get_user_notifications(db, user_id, is_read)
        except ValueError as err:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(err))

    def mark_as_read(self, db: Session, id: int) -> Any:
        try:
            return self.service.mark_as_read(db, id)
        except ValueError as err:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(err))

notification_controller = NotificationController()
