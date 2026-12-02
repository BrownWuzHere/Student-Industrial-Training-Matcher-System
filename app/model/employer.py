from datetime import datetime
from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.database import Base

class Employer(Base):
    """
    Host Organisation profile and internship opportunity posting with coordinator verification.
    """
    __tablename__ = "employers"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False, index=True)
    company_name = Column(String(150), nullable=False, index=True)
    rc_number = Column(String(50), unique=True, nullable=True, index=True)  # Corporate Affairs Commission Reg Number
    industry_sector = Column(String(80), nullable=False, index=True)
    address = Column(String(255), nullable=False)
    city = Column(String(50), nullable=False)
    state = Column(String(50), nullable=False)
    latitude = Column(Numeric(10, 7), nullable=False)   # Office GPS Latitude for distance scoring
    longitude = Column(Numeric(10, 7), nullable=False)  # Office GPS Longitude for distance scoring
    website = Column(String(150), nullable=True)
    contact_phone = Column(String(25), nullable=False)
    
    # Embedded Internship Posting details
    opportunity_title = Column(String(120), nullable=True, index=True)
    opportunity_description = Column(Text, nullable=True)
    required_skills = Column(Text, nullable=True)        # Comma-separated required skills and weights
    slots_available = Column(Integer, default=1, nullable=False)
    stipend_amount = Column(Numeric(10, 2), default=0.00, nullable=False)
    work_mode = Column(String(20), default="ONSITE", nullable=False)  # 'ONSITE', 'REMOTE', 'HYBRID'
    duration_weeks = Column(Integer, default=24, nullable=False)

    verification_status = Column(String(20), default="PENDING", nullable=False, index=True)  # 'PENDING', 'VERIFIED', 'REJECTED'
    verified_at = Column(DateTime, nullable=True)
    verified_by_user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", foreign_keys=[user_id], back_populates="employer_profile")
    verified_by_user = relationship("User", foreign_keys=[verified_by_user_id])
    recommendations = relationship("MatchRecommendation", back_populates="employer", cascade="all, delete-orphan")
    placements = relationship("Placement", foreign_keys="[Placement.employer_id]", back_populates="employer")
