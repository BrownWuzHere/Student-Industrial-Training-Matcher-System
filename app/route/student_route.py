from typing import Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.controller.student_controller import student_controller
from app.schema.student import StudentCreate, StudentUpdate, StudentResponse
from app.schema.common import PaginatedResponse, RealtimeSearchResult, MessageResponse, DeleteAllResult

router = APIRouter(prefix="/students", tags=["Students"])

@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED, summary="Insert Student")
def insert_student(payload: StudentCreate, db: Session = Depends(get_db)):
    """Insert student profile with SIWES academic eligibility."""
    return student_controller.insert(db, payload)

@router.get("/search", response_model=RealtimeSearchResult[StudentResponse], summary="Real-time Search Students")
def search_students(
    q: str = Query(..., min_length=1, description="Live search term"),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    """Search students in real-time across skills, department, matric number."""
    return student_controller.search_realtime(db, query=q, limit=limit, offset=offset)

@router.get("/", response_model=PaginatedResponse[StudentResponse], summary="Paginated Students")
def get_paginated_students(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(10, ge=1, le=100, description="Items per page"),
    search: Optional[str] = Query(None, description="Optional search filter"),
    db: Session = Depends(get_db)
):
    """Retrieve paginated student profiles to optimize page loading."""
    return student_controller.get_paginated(db, page=page, page_size=page_size, search=search)

@router.get("/{id}", response_model=StudentResponse, summary="Get Student by ID")
def get_student_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve single student profile by ID."""
    return student_controller.get_by_id(db, id)

@router.put("/{id}", response_model=StudentResponse, summary="Update Student")
def update_student(id: int, payload: StudentUpdate, db: Session = Depends(get_db)):
    """Update student profile details."""
    return student_controller.update(db, id, payload)

@router.delete("/{id}", response_model=MessageResponse, summary="Delete Student")
def delete_student(id: int, db: Session = Depends(get_db)):
    """Delete student profile by ID."""
    return student_controller.delete(db, id)

@router.delete("/", response_model=DeleteAllResult, summary="Delete All Students")
def delete_all_students(db: Session = Depends(get_db)):
    """Purge all student profiles."""
    return student_controller.delete_all(db)
