from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from app.database import Base

class AuditLog(Base):
    """
    Audit Trail entity capturing system-wide data mutations, administrative actions,
    and security events for compliance, accountability, and traceability.
    """
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    action = Column(String(50), nullable=False, index=True)  # e.g., 'INSERT', 'UPDATE', 'DELETE', 'APPROVE_PLACEMENT', 'LOGIN'
    entity_name = Column(String(50), nullable=False, index=True)  # e.g., 'placements', 'employers', 'users'
    entity_id = Column(String(50), nullable=True, index=True)  # Primary key value of the mutated record
    old_values = Column(Text, nullable=True)  # JSON-encoded state before change
    new_values = Column(Text, nullable=True)  # JSON-encoded state after change
    ip_address = Column(String(45), nullable=True)  # Supports IPv4 and IPv6
    user_agent = Column(String(255), nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)

    # Relationships
    user = relationship("User", back_populates="audit_logs")

    __table_args__ = (
        Index("ix_audit_entity_lookup", "entity_name", "entity_id"),
    )
