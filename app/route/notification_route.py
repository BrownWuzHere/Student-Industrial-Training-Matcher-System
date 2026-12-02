from typing import Optional, List
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.controller.notification_controller import notification_controller
from app.schema.notification import NotificationCreate, NotificationUpdate, NotificationResponse
from app.schema.common import PaginatedResponse, RealtimeSearchResult, MessageResponse, DeleteAllResult

router = APIRouter(prefix="/notifications", tags=["Notifications"])

@router.post("/", response_model=NotificationResponse, status_code=status.HTTP_201_CREATED, summary="Insert Notification")
def insert_notification(payload: NotificationCreate, db: Session = Depends(get_db)):
    """Insert notification queue item."""
    return notification_controller.insert(db, payload)

@router.get("/user/{user_id}", response_model=List[NotificationResponse], summary="Get User Notifications")
def get_user_notifications(
    user_id: int,
    is_read: Optional[bool] = Query(None, description="Filter by read status"),
    db: Session = Depends(get_db)
):
    """Retrieve notifications specific to a user."""
    return notification_controller.get_user_notifications(db, user_id=user_id, is_read=is_read)

@router.put("/{id}/read", response_model=NotificationResponse, summary="Mark Notification as Read")
def mark_notification_as_read(id: int, db: Session = Depends(get_db)):
    """Mark a notification as read."""
    return notification_controller.mark_as_read(db, id)

@router.get("/search", response_model=RealtimeSearchResult[NotificationResponse], summary="Real-time Search Notifications")
def search_notifications(
    q: str = Query(..., min_length=1, description="Live search term"),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    """Search notifications in real-time."""
    return notification_controller.search_realtime(db, query=q, limit=limit, offset=offset)

@router.get("/", response_model=PaginatedResponse[NotificationResponse], summary="Paginated Notifications")
def get_paginated_notifications(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(10, ge=1, le=100, description="Items per page"),
    search: Optional[str] = Query(None, description="Optional search filter"),
    db: Session = Depends(get_db)
):
    """Retrieve paginated notifications to optimize page loading."""
    return notification_controller.get_paginated(db, page=page, page_size=page_size, search=search)

@router.get("/{id}", response_model=NotificationResponse, summary="Get Notification by ID")
def get_notification_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve single notification by ID."""
    return notification_controller.get_by_id(db, id)

@router.put("/{id}", response_model=NotificationResponse, summary="Update Notification")
def update_notification(id: int, payload: NotificationUpdate, db: Session = Depends(get_db)):
    """Update notification message or state."""
    return notification_controller.update(db, id, payload)

@router.delete("/{id}", response_model=MessageResponse, summary="Delete Notification")
def delete_notification(id: int, db: Session = Depends(get_db)):
    """Delete single notification."""
    return notification_controller.delete(db, id)

@router.delete("/", response_model=DeleteAllResult, summary="Delete All Notifications")
def delete_all_notifications(db: Session = Depends(get_db)):
    """Purge all notifications."""
    return notification_controller.delete_all(db)
