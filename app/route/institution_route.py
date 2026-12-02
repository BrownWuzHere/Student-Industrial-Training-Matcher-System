from typing import Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.controller.institution_controller import institution_controller
from app.schema.academic import InstitutionCreate, InstitutionUpdate, InstitutionResponse
from app.schema.common import PaginatedResponse, RealtimeSearchResult, MessageResponse, DeleteAllResult

router = APIRouter(prefix="/institutions", tags=["Institutions"])

@router.post("/", response_model=InstitutionResponse, status_code=status.HTTP_201_CREATED, summary="Insert Institution")
def insert_institution(payload: InstitutionCreate, db: Session = Depends(get_db)):
    """Insert tertiary educational institution."""
    return institution_controller.insert(db, payload)

@router.get("/search", response_model=RealtimeSearchResult[InstitutionResponse], summary="Real-time Search Institutions")
def search_institutions(
    q: str = Query(..., min_length=1, description="Live search term"),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    """Search institutions in real-time by name, code, state, city."""
    return institution_controller.search_realtime(db, query=q, limit=limit, offset=offset)

@router.get("/", response_model=PaginatedResponse[InstitutionResponse], summary="Paginated Institutions")
def get_paginated_institutions(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(10, ge=1, le=100, description="Items per page"),
    search: Optional[str] = Query(None, description="Optional search filter"),
    db: Session = Depends(get_db)
):
    """Retrieve paginated institutions with page optimization."""
    return institution_controller.get_paginated(db, page=page, page_size=page_size, search=search)

@router.get("/{id}", response_model=InstitutionResponse, summary="Get Institution by ID")
def get_institution_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve institution by ID."""
    return institution_controller.get_by_id(db, id)

@router.put("/{id}", response_model=InstitutionResponse, summary="Update Institution")
def update_institution(id: int, payload: InstitutionUpdate, db: Session = Depends(get_db)):
    """Update institution details."""
    return institution_controller.update(db, id, payload)

@router.delete("/{id}", response_model=MessageResponse, summary="Delete Institution")
def delete_institution(id: int, db: Session = Depends(get_db)):
    """Delete single institution."""
    return institution_controller.delete(db, id)

@router.delete("/", response_model=DeleteAllResult, summary="Delete All Institutions")
def delete_all_institutions(db: Session = Depends(get_db)):
    """Purge all institutions."""
    return institution_controller.delete_all(db)
