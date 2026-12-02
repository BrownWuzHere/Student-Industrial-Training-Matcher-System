from typing import Any
from sqlalchemy.orm import Session
from app.repository.role_repository import role_repository, RoleRepository
from app.schema.role import RoleCreate, RoleUpdate
from app.service.base_service import BaseService

class RoleService(BaseService[RoleRepository]):
    """Service layer managing business logic for Authorization Roles."""
    def __init__(self):
        super().__init__(role_repository, entity_name="Role")

    def insert(self, db: Session, data: RoleCreate) -> Any:
        existing = self.repository.get_by_name(db, data.name.strip().upper())
        if existing:
            raise ValueError(f"Role with name '{data.name}' already exists.")

        create_data = data.dict()
        create_data["name"] = create_data["name"].strip().upper()
        return self.repository.create(db, create_data)

    def update(self, db: Session, id: int, data: RoleUpdate) -> Any:
        self.get_by_id(db, id)
        update_data = data.dict(exclude_unset=True)
        if "name" in update_data and update_data["name"]:
            normalized_name = update_data["name"].strip().upper()
            existing = self.repository.get_by_name(db, normalized_name)
            if existing and existing.id != id:
                raise ValueError(f"Role name '{normalized_name}' already exists.")
            update_data["name"] = normalized_name

        return self.repository.update(db, id, update_data)

role_service = RoleService()
