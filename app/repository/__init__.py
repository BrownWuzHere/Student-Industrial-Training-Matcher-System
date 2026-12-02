from app.repository.base import BaseRepository
from app.repository.user_repository import UserRepository, user_repository
from app.repository.role_repository import RoleRepository, role_repository
from app.repository.institution_repository import InstitutionRepository, institution_repository
from app.repository.student_repository import StudentRepository, student_repository
from app.repository.employer_repository import EmployerRepository, employer_repository
from app.repository.placement_repository import PlacementRepository, placement_repository
from app.repository.match_recommendation_repository import MatchRecommendationRepository, match_recommendation_repository
from app.repository.notification_repository import NotificationRepository, notification_repository
from app.repository.audit_log_repository import AuditLogRepository, audit_log_repository

__all__ = [
    "BaseRepository",
    "UserRepository", "user_repository",
    "RoleRepository", "role_repository",
    "InstitutionRepository", "institution_repository",
    "StudentRepository", "student_repository",
    "EmployerRepository", "employer_repository",
    "PlacementRepository", "placement_repository",
    "MatchRecommendationRepository", "match_recommendation_repository",
    "NotificationRepository", "notification_repository",
    "AuditLogRepository", "audit_log_repository",
]
