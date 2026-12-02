from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.orm import relationship
from app.database import Base

class Institution(Base):
    """
    Tertiary educational institutions (e.g., Nile University of Nigeria).
    """
    __tablename__ = "institutions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(150), unique=True, nullable=False, index=True)
    code = Column(String(20), unique=True, nullable=False, index=True)  # e.g., 'NUN'
    state = Column(String(50), nullable=False)
    city = Column(String(50), nullable=False)
    departments_offered = Column(Text, nullable=True)  # List of SIWES departments offered
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    # Relationships
    students = relationship("Student", back_populates="institution")
