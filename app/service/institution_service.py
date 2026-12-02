from typing import Any
from sqlalchemy.orm import Session
from app.repository.institution_repository import institution_repository, InstitutionRepository
from app.schema.academic import InstitutionCreate, InstitutionUpdate
from app.service.base_service import BaseService

class InstitutionService(BaseService[InstitutionRepository]):
    """Service layer managing business logic for Tertiary Institutions."""
    def __init__(self):
        super().__init__(institution_repository, entity_name="Institution")

    def insert(self, db: Session, data: InstitutionCreate) -> Any:
        existing = self.repository.get_by_code(db, data.code.strip().upper())
        if existing:
            raise ValueError(f"Institution with code '{data.code}' already exists.")

        create_data = data.dict()
        create_data["code"] = create_data["code"].strip().upper()
        return self.repository.create(db, create_data)

    def update(self, db: Session, id: int, data: InstitutionUpdate) -> Any:
        self.get_by_id(db, id)
        update_data = data.dict(exclude_unset=True)
        if "code" in update_data and update_data["code"]:
            normalized_code = update_data["code"].strip().upper()
            existing = self.repository.get_by_code(db, normalized_code)
            if existing and existing.id != id:
                raise ValueError(f"Institution code '{normalized_code}' already in use.")
            update_data["code"] = normalized_code

        return self.repository.update(db, id, update_data)

institution_service = InstitutionService()
