from typing import Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.controller.role_controller import role_controller
from app.schema.role import RoleCreate, RoleUpdate, RoleResponse
from app.schema.common import PaginatedResponse, RealtimeSearchResult, MessageResponse, DeleteAllResult

router = APIRouter(prefix="/roles", tags=["Roles"])

@router.post("/", response_model=RoleResponse, status_code=status.HTTP_201_CREATED, summary="Insert Role")
def insert_role(payload: RoleCreate, db: Session = Depends(get_db)):
    """Insert a new role."""
    return role_controller.insert(db, payload)

@router.get("/search", response_model=RealtimeSearchResult[RoleResponse], summary="Real-time Search Roles")
def search_roles(
    q: str = Query(..., min_length=1, description="Live search term"),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    """Search roles in real-time."""
    return role_controller.search_realtime(db, query=q, limit=limit, offset=offset)

@router.get("/", response_model=PaginatedResponse[RoleResponse], summary="Paginated Roles")
def get_paginated_roles(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(10, ge=1, le=100, description="Items per page"),
    search: Optional[str] = Query(None, description="Optional search filter"),
    db: Session = Depends(get_db)
):
    """Retrieve paginated roles to optimize page rendering."""
    return role_controller.get_paginated(db, page=page, page_size=page_size, search=search)

@router.get("/{id}", response_model=RoleResponse, summary="Get Role by ID")
def get_role_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve single role by ID."""
    return role_controller.get_by_id(db, id)

@router.put("/{id}", response_model=RoleResponse, summary="Update Role")
def update_role(id: int, payload: RoleUpdate, db: Session = Depends(get_db)):
    """Update role details."""
    return role_controller.update(db, id, payload)

@router.delete("/{id}", response_model=MessageResponse, summary="Delete Role")
def delete_role(id: int, db: Session = Depends(get_db)):
    """Delete single role by ID."""
    return role_controller.delete(db, id)

@router.delete("/", response_model=DeleteAllResult, summary="Delete All Roles")
def delete_all_roles(db: Session = Depends(get_db)):
    """Purge all roles."""
    return role_controller.delete_all(db)
