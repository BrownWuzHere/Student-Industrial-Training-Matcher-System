from typing import Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.controller.placement_controller import placement_controller
from app.schema.placement import PlacementCreate, PlacementUpdate, PlacementResponse
from app.schema.common import PaginatedResponse, RealtimeSearchResult, MessageResponse, DeleteAllResult

router = APIRouter(prefix="/placements", tags=["Placements"])

@router.post("/", response_model=PlacementResponse, status_code=status.HTTP_201_CREATED, summary="Insert Placement")
def insert_placement(payload: PlacementCreate, db: Session = Depends(get_db)):
    """Insert placement and tripartite contract."""
    return placement_controller.insert(db, payload)

@router.get("/search", response_model=RealtimeSearchResult[PlacementResponse], summary="Real-time Search Placements")
def search_placements(
    q: str = Query(..., min_length=1, description="Live search term"),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    """Search placements in real-time across status and supervisor feedback."""
    return placement_controller.search_realtime(db, query=q, limit=limit, offset=offset)

@router.get("/", response_model=PaginatedResponse[PlacementResponse], summary="Paginated Placements")
def get_paginated_placements(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(10, ge=1, le=100, description="Items per page"),
    search: Optional[str] = Query(None, description="Optional search filter"),
    db: Session = Depends(get_db)
):
    """Retrieve paginated placements to optimize page loading."""
    return placement_controller.get_paginated(db, page=page, page_size=page_size, search=search)

@router.get("/{id}", response_model=PlacementResponse, summary="Get Placement by ID")
def get_placement_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve placement by ID."""
    return placement_controller.get_by_id(db, id)

@router.put("/{id}", response_model=PlacementResponse, summary="Update Placement")
def update_placement(id: int, payload: PlacementUpdate, db: Session = Depends(get_db)):
    """Update placement status and logbook assessment."""
    return placement_controller.update(db, id, payload)

@router.delete("/{id}", response_model=MessageResponse, summary="Delete Placement")
def delete_placement(id: int, db: Session = Depends(get_db)):
    """Delete placement by ID."""
    return placement_controller.delete(db, id)

@router.delete("/", response_model=DeleteAllResult, summary="Delete All Placements")
def delete_all_placements(db: Session = Depends(get_db)):
    """Purge all placements."""
    return placement_controller.delete_all(db)
