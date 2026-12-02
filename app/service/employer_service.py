from typing import Any
from sqlalchemy.orm import Session
from app.repository.employer_repository import employer_repository, EmployerRepository
from app.repository.user_repository import user_repository
from app.schema.employer import EmployerCreate, EmployerUpdate
from app.service.base_service import BaseService

class EmployerService(BaseService[EmployerRepository]):
    """Service layer managing business logic for Employer & Internship postings."""
    def __init__(self):
        super().__init__(employer_repository, entity_name="Employer")

    def insert(self, db: Session, data: EmployerCreate) -> Any:
        user = user_repository.get_by_id(db, data.user_id)
        if not user:
            raise ValueError(f"Cannot create Employer: User ID {data.user_id} does not exist.")

        existing_user_employer = self.repository.get_by_user_id(db, data.user_id)
        if existing_user_employer:
            raise ValueError(f"An employer profile already exists for User ID {data.user_id}.")

        if data.rc_number:
            existing_rc = self.repository.get_by_rc_number(db, data.rc_number.strip())
            if existing_rc:
                raise ValueError(f"Employer with CAC RC Number '{data.rc_number}' already registered.")

        return self.repository.create(db, data)

    def update(self, db: Session, id: int, data: EmployerUpdate) -> Any:
        self.get_by_id(db, id)
        update_data = data.dict(exclude_unset=True)

        if "rc_number" in update_data and update_data["rc_number"]:
            rc = update_data["rc_number"].strip()
            existing = self.repository.get_by_rc_number(db, rc)
            if existing and existing.id != id:
                raise ValueError(f"RC Number '{rc}' already in use by another company.")
            update_data["rc_number"] = rc

        return self.repository.update(db, id, update_data)

employer_service = EmployerService()
