from app.schema.common import (
    PaginationParams,
    PaginatedResponse,
    RealtimeSearchResult,
    MessageResponse,
    DeleteAllResult,
)
from app.schema.user import UserBase, UserCreate, UserUpdate, UserResponse
from app.schema.role import RoleBase, RoleCreate, RoleUpdate, RoleResponse
from app.schema.academic import InstitutionBase, InstitutionCreate, InstitutionUpdate, InstitutionResponse
from app.schema.student import StudentBase, StudentCreate, StudentUpdate, StudentResponse
from app.schema.employer import EmployerBase, EmployerCreate, EmployerUpdate, EmployerResponse
from app.schema.placement import PlacementBase, PlacementCreate, PlacementUpdate, PlacementResponse
from app.schema.matching import MatchRecommendationBase, MatchRecommendationCreate, MatchRecommendationUpdate, MatchRecommendationResponse
from app.schema.notification import NotificationBase, NotificationCreate, NotificationUpdate, NotificationResponse
from app.schema.audit import AuditLogBase, AuditLogCreate, AuditLogUpdate, AuditLogResponse

__all__ = [
    "PaginationParams",
    "PaginatedResponse",
    "RealtimeSearchResult",
    "MessageResponse",
    "DeleteAllResult",
    "UserBase", "UserCreate", "UserUpdate", "UserResponse",
    "RoleBase", "RoleCreate", "RoleUpdate", "RoleResponse",
    "InstitutionBase", "InstitutionCreate", "InstitutionUpdate", "InstitutionResponse",
    "StudentBase", "StudentCreate", "StudentUpdate", "StudentResponse",
    "EmployerBase", "EmployerCreate", "EmployerUpdate", "EmployerResponse",
    "PlacementBase", "PlacementCreate", "PlacementUpdate", "PlacementResponse",
    "MatchRecommendationBase", "MatchRecommendationCreate", "MatchRecommendationUpdate", "MatchRecommendationResponse",
    "NotificationBase", "NotificationCreate", "NotificationUpdate", "NotificationResponse",
    "AuditLogBase", "AuditLogCreate", "AuditLogUpdate", "AuditLogResponse",
]
