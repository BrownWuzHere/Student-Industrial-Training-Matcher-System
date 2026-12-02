import math
from typing import Generic, TypeVar, Type, Optional, List, Tuple, Any
from sqlalchemy.orm import Session
from sqlalchemy import or_, func
from app.database import Base

ModelType = TypeVar("ModelType", bound=Base)

class BaseRepository(Generic[ModelType]):
    """
    Base Repository pattern handling data extraction and persistence for SQLAlchemy models.
    Shields the Service layer from direct coupling to SQLAlchemy database models.
    """
    def __init__(self, model: Type[ModelType]):
        self.model = model

    def create(self, db: Session, obj_in: Any) -> ModelType:
        """Insert a single record into the database."""
        if hasattr(obj_in, "dict"):
            data = obj_in.dict(exclude_unset=True)
        elif hasattr(obj_in, "model_dump"):
            data = obj_in.model_dump(exclude_unset=True)
        elif isinstance(obj_in, dict):
            data = obj_in
        else:
            data = vars(obj_in)
            
        db_obj = self.model(**data)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_by_id(self, db: Session, id: Any) -> Optional[ModelType]:
        """Retrieve a single record by its primary key ID."""
        return db.query(self.model).filter(self.model.id == id).first()

    def get_all(self, db: Session, skip: int = 0, limit: int = 100) -> List[ModelType]:
        """Retrieve all records with simple skip and limit."""
        return db.query(self.model).offset(skip).limit(limit).all()

    def update(self, db: Session, id: Any, obj_in: Any) -> Optional[ModelType]:
        """Update an existing record by ID."""
        db_obj = self.get_by_id(db, id)
        if not db_obj:
            return None

        if hasattr(obj_in, "dict"):
            update_data = obj_in.dict(exclude_unset=True)
        elif hasattr(obj_in, "model_dump"):
            update_data = obj_in.model_dump(exclude_unset=True)
        elif isinstance(obj_in, dict):
            update_data = obj_in
        else:
            update_data = vars(obj_in)

        for field, value in update_data.items():
            if hasattr(db_obj, field) and value is not None:
                setattr(db_obj, field, value)

        db.commit()
        db.refresh(db_obj)
        return db_obj

    def delete(self, db: Session, id: Any) -> bool:
        """Delete a single record by ID."""
        db_obj = self.get_by_id(db, id)
        if not db_obj:
            return False
        db.delete(db_obj)
        db.commit()
        return True

    def delete_all(self, db: Session) -> int:
        """Delete all records in the table. Returns number of rows deleted."""
        count = db.query(self.model).delete()
        db.commit()
        return count

    def search(
        self,
        db: Session,
        query: str,
        search_fields: List[str],
        limit: int = 50,
        offset: int = 0
    ) -> Tuple[List[ModelType], int]:
        """
        Real-time search across specified text fields with live prefix/substring matching.
        Returns matching records and total matching count.
        """
        if not query or not search_fields:
            total = db.query(self.model).count()
            results = db.query(self.model).offset(offset).limit(limit).all()
            return results, total

        filters = []
        for field in search_fields:
            if hasattr(self.model, field):
                column_attr = getattr(self.model, field)
                filters.append(column_attr.ilike(f"%{query}%"))

        if not filters:
            return [], 0

        q = db.query(self.model).filter(or_(*filters))
        total = q.count()
        results = q.offset(offset).limit(limit).all()
        return results, total

    def get_paginated(
        self,
        db: Session,
        page: int = 1,
        page_size: int = 10,
        search_query: Optional[str] = None,
        search_fields: Optional[List[str]] = None
    ) -> Tuple[List[ModelType], int, int]:
        """
        Paginate records to optimize performance.
        Returns: (items, total_count, total_pages)
        """
        page = max(1, page)
        page_size = max(1, min(page_size, 100))
        offset = (page - 1) * page_size

        query = db.query(self.model)

        if search_query and search_fields:
            filters = []
            for field in search_fields:
                if hasattr(self.model, field):
                    column_attr = getattr(self.model, field)
                    filters.append(column_attr.ilike(f"%{search_query}%"))
            if filters:
                query = query.filter(or_(*filters))

        total = query.count()
        total_pages = math.ceil(total / page_size) if total > 0 else 1
        items = query.offset(offset).limit(page_size).all()
        return items, total, total_pages
