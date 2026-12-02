from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from app.model.student import Student
from app.repository.base import BaseRepository

class StudentRepository(BaseRepository[Student]):
    """Data extraction & persistence layer for Student model."""
    def __init__(self):
        super().__init__(Student)
        self.searchable_fields = ["matric_number", "department_name", "skills", "proficiency_summary", "preferred_location"]

    def get_by_matric(self, db: Session, matric_number: str) -> Optional[Student]:
        return db.query(Student).filter(Student.matric_number == matric_number).first()

    def get_by_user_id(self, db: Session, user_id: int) -> Optional[Student]:
        return db.query(Student).filter(Student.user_id == user_id).first()

    def search_students(self, db: Session, query: str, limit: int = 50, offset: int = 0) -> Tuple[List[Student], int]:
        return self.search(db, query, self.searchable_fields, limit, offset)

    def paginate_students(self, db: Session, page: int = 1, page_size: int = 10, search: Optional[str] = None):
        return self.get_paginated(db, page, page_size, search, self.searchable_fields)

student_repository = StudentRepository()
