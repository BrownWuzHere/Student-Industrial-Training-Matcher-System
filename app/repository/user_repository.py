from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from app.model.user import User
from app.repository.base import BaseRepository

class UserRepository(BaseRepository[User]):
    """Data extraction & persistence layer for User model."""
    def __init__(self):
        super().__init__(User)
        self.searchable_fields = ["email", "first_name", "last_name", "phone_number"]

    def get_by_email(self, db: Session, email: str) -> Optional[User]:
        return db.query(User).filter(User.email == email).first()

    def search_users(self, db: Session, query: str, limit: int = 50, offset: int = 0) -> Tuple[List[User], int]:
        return self.search(db, query, self.searchable_fields, limit, offset)

    def paginate_users(self, db: Session, page: int = 1, page_size: int = 10, search: Optional[str] = None):
        return self.get_paginated(db, page, page_size, search, self.searchable_fields)

user_repository = UserRepository()
