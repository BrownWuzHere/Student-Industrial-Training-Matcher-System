from typing import Any
from sqlalchemy.orm import Session
from app.repository.placement_repository import placement_repository, PlacementRepository
from app.repository.student_repository import student_repository
from app.repository.employer_repository import employer_repository
from app.repository.user_repository import user_repository
from app.schema.placement import PlacementCreate, PlacementUpdate
from app.service.base_service import BaseService

class PlacementService(BaseService[PlacementRepository]):
    """Service layer managing business logic for Industrial Placement contracts."""
    def __init__(self):
        super().__init__(placement_repository, entity_name="Placement")

    def insert(self, db: Session, data: PlacementCreate) -> Any:
        # Validate student existence
        student = student_repository.get_by_id(db, data.student_id)
        if not student:
            raise ValueError(f"Student ID {data.student_id} not found.")

        # Validate employer existence
        employer = employer_repository.get_by_id(db, data.employer_id)
        if not employer:
            raise ValueError(f"Employer ID {data.employer_id} not found.")

        # Validate coordinator existence
        coordinator = user_repository.get_by_id(db, data.coordinator_id)
        if not coordinator:
            raise ValueError(f"Coordinator (User ID) {data.coordinator_id} not found.")

        # Check unique student-employer placement
        existing = self.repository.get_by_student_and_employer(db, data.student_id, data.employer_id)
        if existing:
            raise ValueError(f"A placement contract already exists for Student {data.student_id} and Employer {data.employer_id}.")

        if data.start_date >= data.end_date:
            raise ValueError("Placement start_date must be earlier than end_date.")

        return self.repository.create(db, data)

    def update(self, db: Session, id: int, data: PlacementUpdate) -> Any:
        existing = self.get_by_id(db, id)
        update_data = data.dict(exclude_unset=True)

        start = update_data.get("start_date", existing.start_date)
        end = update_data.get("end_date", existing.end_date)
        if start and end and start >= end:
            raise ValueError("Placement start_date must be strictly earlier than end_date.")

        return self.repository.update(db, id, update_data)

placement_service = PlacementService()
