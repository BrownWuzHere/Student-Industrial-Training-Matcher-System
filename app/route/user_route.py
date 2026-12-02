from typing import Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.controller.user_controller import user_controller
from app.schema.user import UserCreate, UserUpdate, UserResponse
from app.schema.common import PaginatedResponse, RealtimeSearchResult, MessageResponse, DeleteAllResult

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED, summary="Insert User")
def insert_user(payload: UserCreate, db: Session = Depends(get_db)):
    """Insert a new user account with secure credential hashing."""
    return user_controller.insert(db, payload)

@router.get("/search", response_model=RealtimeSearchResult[UserResponse], summary="Real-time Search Users")
def search_users(
    q: str = Query(..., min_length=1, description="Live search term"),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    """Search users in real-time across name, email, and phone."""
    return user_controller.search_realtime(db, query=q, limit=limit, offset=offset)

@router.get("/", response_model=PaginatedResponse[UserResponse], summary="Paginated Users")
def get_paginated_users(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(10, ge=1, le=100, description="Items per page"),
    search: Optional[str] = Query(None, description="Optional search filter"),
    db: Session = Depends(get_db)
):
    """Retrieve paginated users with page optimization."""
    return user_controller.get_paginated(db, page=page, page_size=page_size, search=search)

@router.get("/{id}", response_model=UserResponse, summary="Get User by ID")
def get_user_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve single user details by primary key ID."""
    return user_controller.get_by_id(db, id)

@router.put("/{id}", response_model=UserResponse, summary="Update User")
def update_user(id: int, payload: UserUpdate, db: Session = Depends(get_db)):
    """Update existing user record."""
    return user_controller.update(db, id, payload)

@router.delete("/{id}", response_model=MessageResponse, summary="Delete User")
def delete_user(id: int, db: Session = Depends(get_db)):
    """Delete a single user record by ID."""
    return user_controller.delete(db, id)

@router.delete("/", response_model=DeleteAllResult, summary="Delete All Users")
def delete_all_users(db: Session = Depends(get_db)):
    """Bulk delete all users."""
    return user_controller.delete_all(db)
