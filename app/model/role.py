from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.orm import relationship
from app.database import Base

class Role(Base):
    """
    Role entity encapsulating system authorization levels (STUDENT, EMPLOYER, COORDINATOR, ADMIN, SUPERVISOR).
    """
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(50), unique=True, index=True, nullable=False)
    description = Column(String(255), nullable=True)
    permissions_summary = Column(Text, nullable=True)  # Comma-separated or JSON list of permission codes
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    users = relationship("User", secondary="user_roles", back_populates="roles")
