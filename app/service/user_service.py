import hashlib
from typing import Optional, List, Tuple, Any
from sqlalchemy.orm import Session
from app.repository.user_repository import user_repository, UserRepository
from app.schema.user import UserCreate, UserUpdate
from app.service.base_service import BaseService

class UserService(BaseService[UserRepository]):
    """Service layer managing business logic for User accounts."""
    def __init__(self):
        super().__init__(user_repository, entity_name="User")

    def _hash_password(self, password: str) -> str:
        """Hash plain password using SHA-256 for secure credential persistence."""
        return hashlib.sha256(password.encode("utf-8")).hexdigest()

    def insert(self, db: Session, data: UserCreate) -> Any:
        # Business logic: Check email uniqueness
        existing_user = self.repository.get_by_email(db, data.email)
        if existing_user:
            raise ValueError(f"User with email '{data.email}' already exists.")

        create_data = data.dict()
        plain_password = create_data.pop("password")
        create_data["password_hash"] = self._hash_password(plain_password)
        return self.repository.create(db, create_data)

    def update(self, db: Session, id: int, data: UserUpdate) -> Any:
        self.get_by_id(db, id)  # Ensure existence
        update_data = data.dict(exclude_unset=True)

        if "email" in update_data and update_data["email"]:
            existing = self.repository.get_by_email(db, update_data["email"])
            if existing and existing.id != id:
                raise ValueError(f"Email '{update_data['email']}' is already in use by another account.")

        if "password" in update_data and update_data["password"]:
            update_data["password_hash"] = self._hash_password(update_data.pop("password"))

        return self.repository.update(db, id, update_data)

user_service = UserService()
