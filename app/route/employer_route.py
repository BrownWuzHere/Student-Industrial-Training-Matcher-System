from typing import Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.controller.employer_controller import employer_controller
from app.schema.employer import EmployerCreate, EmployerUpdate, EmployerResponse
from app.schema.common import PaginatedResponse, RealtimeSearchResult, MessageResponse, DeleteAllResult

router = APIRouter(prefix="/employers", tags=["Employers"])

@router.post("/", response_model=EmployerResponse, status_code=status.HTTP_201_CREATED, summary="Insert Employer")
def insert_employer(payload: EmployerCreate, db: Session = Depends(get_db)):
    """Insert employer profile with CAC verification data."""
    return employer_controller.insert(db, payload)

@router.get("/search", response_model=RealtimeSearchResult[EmployerResponse], summary="Real-time Search Employers")
def search_employers(
    q: str = Query(..., min_length=1, description="Live search term"),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    """Search employers in real-time across company name, industry, and skills."""
    return employer_controller.search_realtime(db, query=q, limit=limit, offset=offset)

@router.get("/", response_model=PaginatedResponse[EmployerResponse], summary="Paginated Employers")
def get_paginated_employers(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(10, ge=1, le=100, description="Items per page"),
    search: Optional[str] = Query(None, description="Optional search filter"),
    db: Session = Depends(get_db)
):
    """Retrieve paginated employers to optimize page loading."""
    return employer_controller.get_paginated(db, page=page, page_size=page_size, search=search)

@router.get("/{id}", response_model=EmployerResponse, summary="Get Employer by ID")
def get_employer_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve employer details by ID."""
    return employer_controller.get_by_id(db, id)

@router.put("/{id}", response_model=EmployerResponse, summary="Update Employer")
def update_employer(id: int, payload: EmployerUpdate, db: Session = Depends(get_db)):
    """Update employer profile."""
    return employer_controller.update(db, id, payload)

@router.delete("/{id}", response_model=MessageResponse, summary="Delete Employer")
def delete_employer(id: int, db: Session = Depends(get_db)):
    """Delete employer profile by ID."""
    return employer_controller.delete(db, id)

@router.delete("/", response_model=DeleteAllResult, summary="Delete All Employers")
def delete_all_employers(db: Session = Depends(get_db)):
    """Purge all employer profiles."""
    return employer_controller.delete_all(db)
