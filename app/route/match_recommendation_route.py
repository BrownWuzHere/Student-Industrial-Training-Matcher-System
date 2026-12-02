from typing import Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.controller.match_recommendation_controller import match_recommendation_controller
from app.schema.matching import MatchRecommendationCreate, MatchRecommendationUpdate, MatchRecommendationResponse
from app.schema.common import PaginatedResponse, RealtimeSearchResult, MessageResponse, DeleteAllResult

router = APIRouter(prefix="/match-recommendations", tags=["Match Recommendations"])

@router.post("/", response_model=MatchRecommendationResponse, status_code=status.HTTP_201_CREATED, summary="Insert Recommendation")
def insert_match_recommendation(payload: MatchRecommendationCreate, db: Session = Depends(get_db)):
    """Insert algorithmic recommendation record."""
    return match_recommendation_controller.insert(db, payload)

@router.get("/search", response_model=RealtimeSearchResult[MatchRecommendationResponse], summary="Real-time Search Recommendations")
def search_match_recommendations(
    q: str = Query(..., min_length=1, description="Live search term"),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    """Search match recommendations in real-time by explanation or skill gaps."""
    return match_recommendation_controller.search_realtime(db, query=q, limit=limit, offset=offset)

@router.get("/", response_model=PaginatedResponse[MatchRecommendationResponse], summary="Paginated Recommendations")
def get_paginated_match_recommendations(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(10, ge=1, le=100, description="Items per page"),
    search: Optional[str] = Query(None, description="Optional search filter"),
    db: Session = Depends(get_db)
):
    """Retrieve paginated recommendations to optimize page performance."""
    return match_recommendation_controller.get_paginated(db, page=page, page_size=page_size, search=search)

@router.get("/{id}", response_model=MatchRecommendationResponse, summary="Get Recommendation by ID")
def get_match_recommendation_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve match recommendation by ID."""
    return match_recommendation_controller.get_by_id(db, id)

@router.put("/{id}", response_model=MatchRecommendationResponse, summary="Update Recommendation")
def update_match_recommendation(id: int, payload: MatchRecommendationUpdate, db: Session = Depends(get_db)):
    """Update recommendation scores."""
    return match_recommendation_controller.update(db, id, payload)

@router.delete("/{id}", response_model=MessageResponse, summary="Delete Recommendation")
def delete_match_recommendation(id: int, db: Session = Depends(get_db)):
    """Delete match recommendation by ID."""
    return match_recommendation_controller.delete(db, id)

@router.delete("/", response_model=DeleteAllResult, summary="Delete All Recommendations")
def delete_all_match_recommendations(db: Session = Depends(get_db)):
    """Purge all match recommendations."""
    return match_recommendation_controller.delete_all(db)
