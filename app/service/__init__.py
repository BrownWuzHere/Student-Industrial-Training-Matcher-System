from app.service.base_service import BaseService
from app.service.user_service import UserService, user_service
from app.service.role_service import RoleService, role_service
from app.service.institution_service import InstitutionService, institution_service
from app.service.student_service import StudentService, student_service
from app.service.employer_service import EmployerService, employer_service
from app.service.placement_service import PlacementService, placement_service
from app.service.match_recommendation_service import MatchRecommendationService, match_recommendation_service
from app.service.notification_service import NotificationService, notification_service
from app.service.audit_log_service import AuditLogService, audit_log_service

__all__ = [
    "BaseService",
    "UserService", "user_service",
    "RoleService", "role_service",
    "InstitutionService", "institution_service",
    "StudentService", "student_service",
    "EmployerService", "employer_service",
    "PlacementService", "placement_service",
    "MatchRecommendationService", "match_recommendation_service",
    "NotificationService", "notification_service",
    "AuditLogService", "audit_log_service",
]
