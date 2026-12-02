from typing import Generic, TypeVar, List, Optional
from pydantic import BaseModel, Field

T = TypeVar("T")

class PaginationParams(BaseModel):
    page: int = Field(default=1, ge=1, description="Page number starting at 1")
    page_size: int = Field(default=10, ge=1, le=100, description="Items per page")

class PaginatedResponse(BaseModel, Generic[T]):
    items: List[T]
    total: int
    page: int
    page_size: int
    total_pages: int

class RealtimeSearchResult(BaseModel, Generic[T]):
    query: str
    count: int
    results: List[T]

class MessageResponse(BaseModel):
    message: str
    details: Optional[str] = None

class DeleteAllResult(BaseModel):
    message: str
    deleted_count: int
