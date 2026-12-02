from typing import Generic, TypeVar, Any, Optional
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.service.base_service import BaseService
from app.schema.common import PaginatedResponse, RealtimeSearchResult, MessageResponse, DeleteAllResult

ServiceType = TypeVar("ServiceType", bound=BaseService)

class BaseController(Generic[ServiceType]):
    """
    Base Controller layer processing incoming HTTP communication calls.
    Translates HTTP requests into Service invocations and translates business
    exceptions into standard HTTP status codes (200, 201, 400, 404, 500).
    Strictly decoupled from SQLAlchemy Models.
    """
    def __init__(self, service: ServiceType, resource_name: str = "Resource"):
        self.service = service
        self.resource_name = resource_name

    def insert(self, db: Session, payload: Any) -> Any:
        """Process incoming HTTP request to insert a new entity record."""
        try:
            return self.service.insert(db, payload)
        except ValueError as err:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(err))
        except Exception as err:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"An error occurred while creating {self.resource_name}: {str(err)}"
            )

    def get_by_id(self, db: Session, id: Any) -> Any:
        """Process incoming HTTP request to retrieve a single entity record by ID."""
        try:
            return self.service.get_by_id(db, id)
        except ValueError as err:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(err))

    def update(self, db: Session, id: Any, payload: Any) -> Any:
        """Process incoming HTTP request to update an existing entity record."""
        try:
            return self.service.update(db, id, payload)
        except ValueError as err:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(err))
        except Exception as err:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"An error occurred while updating {self.resource_name}: {str(err)}"
            )

    def delete(self, db: Session, id: Any) -> MessageResponse:
        """Process incoming HTTP request to delete an entity record by ID."""
        try:
            self.service.delete(db, id)
            return MessageResponse(message=f"{self.resource_name} with ID {id} was deleted successfully.")
        except ValueError as err:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(err))
        except Exception as err:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"An error occurred while deleting {self.resource_name}: {str(err)}"
            )

    def delete_all(self, db: Session) -> DeleteAllResult:
        """Process incoming HTTP request to delete all entity records."""
        try:
            count = self.service.delete_all(db)
            return DeleteAllResult(
                message=f"All {self.resource_name} records purged successfully.",
                deleted_count=count
            )
        except Exception as err:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"An error occurred while purging {self.resource_name} records: {str(err)}"
            )

    def search_realtime(
        self,
        db: Session,
        query: str,
        limit: int = 50,
        offset: int = 0
    ) -> RealtimeSearchResult:
        """Process incoming HTTP request for live real-time substring search."""
        try:
            results, total = self.service.search_realtime(db, query, limit=limit, offset=offset)
            return RealtimeSearchResult(query=query, count=total, results=results)
        except Exception as err:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Search failed for {self.resource_name}: {str(err)}"
            )

    def get_paginated(
        self,
        db: Session,
        page: int = 1,
        page_size: int = 10,
        search: Optional[str] = None
    ) -> PaginatedResponse:
        """Process incoming HTTP request for paginated record retrieval to optimize page load."""
        try:
            items, total, total_pages = self.service.get_paginated(
                db=db,
                page=page,
                page_size=page_size,
                search=search
            )
            return PaginatedResponse(
                items=items,
                total=total,
                page=page,
                page_size=page_size,
                total_pages=total_pages
            )
        except Exception as err:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Pagination failed for {self.resource_name}: {str(err)}"
            )
