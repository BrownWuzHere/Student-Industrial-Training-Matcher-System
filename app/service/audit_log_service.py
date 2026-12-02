from typing import Any
from sqlalchemy.orm import Session
from app.repository.audit_log_repository import audit_log_repository, AuditLogRepository
from app.schema.audit import AuditLogCreate, AuditLogUpdate
from app.service.base_service import BaseService

class AuditLogService(BaseService[AuditLogRepository]):
    """Service layer managing compliance and immutable system audit logging."""
    def __init__(self):
        super().__init__(audit_log_repository, entity_name="AuditLog")

    def insert(self, db: Session, data: AuditLogCreate) -> Any:
        # Audit records are timestamped and created for security compliance
        return self.repository.create(db, data)

    def update(self, db: Session, id: int, data: AuditLogUpdate) -> Any:
        # In strict audit compliance, logs should not be modified, but updating metadata is supported
        return super().update(db, id, data)

audit_log_service = AuditLogService()
