from typing import Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.controller.audit_log_controller import audit_log_controller
from app.schema.audit import AuditLogCreate, AuditLogUpdate, AuditLogResponse
from app.schema.common import PaginatedResponse, RealtimeSearchResult, MessageResponse, DeleteAllResult

router = APIRouter(prefix="/audit-logs", tags=["Audit Logs"])

@router.post("/", response_model=AuditLogResponse, status_code=status.HTTP_201_CREATED, summary="Insert Audit Log")
def insert_audit_log(payload: AuditLogCreate, db: Session = Depends(get_db)):
    """Insert immutable system audit entry."""
    return audit_log_controller.insert(db, payload)

@router.get("/search", response_model=RealtimeSearchResult[AuditLogResponse], summary="Real-time Search Audit Logs")
def search_audit_logs(
    q: str = Query(..., min_length=1, description="Live search term"),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db)
):
    """Search audit logs in real-time across action, entity name, and user agent."""
    return audit_log_controller.search_realtime(db, query=q, limit=limit, offset=offset)

@router.get("/", response_model=PaginatedResponse[AuditLogResponse], summary="Paginated Audit Logs")
def get_paginated_audit_logs(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(10, ge=1, le=100, description="Items per page"),
    search: Optional[str] = Query(None, description="Optional search filter"),
    db: Session = Depends(get_db)
):
    """Retrieve paginated audit logs to optimize page performance."""
    return audit_log_controller.get_paginated(db, page=page, page_size=page_size, search=search)

@router.get("/{id}", response_model=AuditLogResponse, summary="Get Audit Log by ID")
def get_audit_log_by_id(id: int, db: Session = Depends(get_db)):
    """Retrieve audit record by ID."""
    return audit_log_controller.get_by_id(db, id)

@router.put("/{id}", response_model=AuditLogResponse, summary="Update Audit Log")
def update_audit_log(id: int, payload: AuditLogUpdate, db: Session = Depends(get_db)):
    """Update audit log metadata."""
    return audit_log_controller.update(db, id, payload)

@router.delete("/{id}", response_model=MessageResponse, summary="Delete Audit Log")
def delete_audit_log(id: int, db: Session = Depends(get_db)):
    """Delete single audit entry."""
    return audit_log_controller.delete(db, id)

@router.delete("/", response_model=DeleteAllResult, summary="Delete All Audit Logs")
def delete_all_audit_logs(db: Session = Depends(get_db)):
    """Purge all audit logs."""
    return audit_log_controller.delete_all(db)
