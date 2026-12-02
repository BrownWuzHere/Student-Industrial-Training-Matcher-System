from typing import Any
from sqlalchemy.orm import Session
from app.repository.student_repository import student_repository, StudentRepository
from app.repository.institution_repository import institution_repository
from app.repository.user_repository import user_repository
from app.schema.student import StudentCreate, StudentUpdate
from app.service.base_service import BaseService

class StudentService(BaseService[StudentRepository]):
    """Service layer managing business logic for Student SIWES profiles."""
    def __init__(self):
        super().__init__(student_repository, entity_name="Student")

    def insert(self, db: Session, data: StudentCreate) -> Any:
        # Validate User existence
        user = user_repository.get_by_id(db, data.user_id)
        if not user:
            raise ValueError(f"Cannot create Student profile: User {data.user_id} does not exist.")

        # Validate unique student profile per user
        existing_profile = self.repository.get_by_user_id(db, data.user_id)
        if existing_profile:
            raise ValueError(f"A student profile already exists for User ID {data.user_id}.")

        # Validate Matric uniqueness
        existing_matric = self.repository.get_by_matric(db, data.matric_number.strip())
        if existing_matric:
            raise ValueError(f"Student with matric number '{data.matric_number}' already registered.")

        # Validate Institution existence
        inst = institution_repository.get_by_id(db, data.institution_id)
        if not inst:
            raise ValueError(f"Institution with ID {data.institution_id} does not exist.")

        # Date validation
        if data.availability_start >= data.availability_end:
            raise ValueError("availability_start must be strictly earlier than availability_end.")

        create_data = data.dict()
        create_data["matric_number"] = create_data["matric_number"].strip()
        return self.repository.create(db, create_data)

    def update(self, db: Session, id: int, data: StudentUpdate) -> Any:
        existing = self.get_by_id(db, id)
        update_data = data.dict(exclude_unset=True)

        if "matric_number" in update_data and update_data["matric_number"]:
            normalized_matric = update_data["matric_number"].strip()
            found = self.repository.get_by_matric(db, normalized_matric)
            if found and found.id != id:
                raise ValueError(f"Matriculation number '{normalized_matric}' is already registered.")
            update_data["matric_number"] = normalized_matric

        if "institution_id" in update_data and update_data["institution_id"]:
            inst = institution_repository.get_by_id(db, update_data["institution_id"])
            if not inst:
                raise ValueError(f"Institution {update_data['institution_id']} does not exist.")

        start = update_data.get("availability_start", existing.availability_start)
        end = update_data.get("availability_end", existing.availability_end)
        if start and end and start >= end:
            raise ValueError("availability_start must be earlier than availability_end.")

        return self.repository.update(db, id, update_data)

student_service = StudentService()
