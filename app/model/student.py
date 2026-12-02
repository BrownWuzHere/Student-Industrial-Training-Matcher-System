from datetime import datetime
from sqlalchemy import Column, Integer, String, Numeric, Date, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.database import Base

class Student(Base):
    """
    Undergraduate student profile capturing SIWES eligibility, skills, and geographical coordinates.
    """
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False, index=True)
    matric_number = Column(String(30), unique=True, nullable=False, index=True)
    institution_id = Column(Integer, ForeignKey("institutions.id", ondelete="RESTRICT"), nullable=False, index=True)
    department_name = Column(String(100), nullable=False)  # e.g., 'Computer Science'
    current_level = Column(Integer, nullable=False)        # e.g., 300, 400
    cgpa = Column(Numeric(3, 2), nullable=True)            # e.g., 4.75
    skills = Column(Text, nullable=True)                   # Comma-separated or JSON list of student competencies
    proficiency_summary = Column(Text, nullable=True)      # e.g., 'Python (Advanced), FastAPI (Intermediate)'
    preferred_location = Column(String(100), nullable=True)
    latitude = Column(Numeric(10, 7), nullable=True)       # GPS Latitude for distance calculation
    longitude = Column(Numeric(10, 7), nullable=True)      # GPS Longitude for distance calculation
    cv_file_url = Column(String(255), nullable=True)
    availability_start = Column(Date, nullable=False)
    availability_end = Column(Date, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    user = relationship("User", back_populates="student_profile")
    institution = relationship("Institution", back_populates="students")
    recommendations = relationship("MatchRecommendation", back_populates="student", cascade="all, delete-orphan")
    placements = relationship("Placement", foreign_keys="[Placement.student_id]", back_populates="student")
