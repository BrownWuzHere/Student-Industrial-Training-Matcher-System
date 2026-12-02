from datetime import datetime
from sqlalchemy import Column, Integer, String, Date, DateTime, ForeignKey, Text, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database import Base

class Placement(Base):
    """
    Unified industrial training placement, application, and supervision contract.
    """
    __tablename__ = "placements"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="RESTRICT"), nullable=False, index=True)
    employer_id = Column(Integer, ForeignKey("employers.id", ondelete="RESTRICT"), nullable=False, index=True)
    coordinator_id = Column(Integer, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False, index=True)
    academic_supervisor_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    industry_supervisor_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    
    # Application & Contract Status
    application_status = Column(String(30), default="APPLIED", nullable=False, index=True)  # 'APPLIED', 'ACCEPTED', 'REJECTED'
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    coordinator_approval_status = Column(String(20), default="PENDING", nullable=False, index=True)  # 'PENDING', 'APPROVED', 'REJECTED'
    placement_status = Column(String(20), default="PENDING", nullable=False, index=True)  # 'PENDING', 'ACTIVE', 'COMPLETED'
    
    # Dual-Supervision, Logbook & Inspection
    logbook_summary = Column(Text, nullable=True)                  # Summary of weekly completed tasks and competencies
    industry_supervisor_feedback = Column(Text, nullable=True)     # Workplace supervisor comments and sign-off
    academic_supervisor_comment = Column(Text, nullable=True)      # University lecturer comments and sign-off
    evaluation_score = Column(Integer, nullable=True)              # Quantitative assessment score (1 - 100)
    supervisor_remarks = Column(Text, nullable=True)               # Final supervisor remarks

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Relationships
    student = relationship("Student", foreign_keys=[student_id], back_populates="placements")
    employer = relationship("Employer", foreign_keys=[employer_id], back_populates="placements")
    coordinator = relationship("User", foreign_keys=[coordinator_id])
    academic_supervisor = relationship("User", foreign_keys=[academic_supervisor_id])
    industry_supervisor = relationship("User", foreign_keys=[industry_supervisor_id])

    __table_args__ = (
        UniqueConstraint("student_id", "employer_id", name="uq_student_employer_placement"),
    )
