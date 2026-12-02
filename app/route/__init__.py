from fastapi import APIRouter
from app.route.user_route import router as user_router
from app.route.role_route import router as role_router
from app.route.institution_route import router as institution_router
from app.route.student_route import router as student_router
from app.route.employer_route import router as employer_router
from app.route.placement_route import router as placement_router
from app.route.match_recommendation_route import router as match_recommendation_router
from app.route.notification_route import router as notification_router
from app.route.audit_log_route import router as audit_log_router

api_router = APIRouter(prefix="/api")

api_router.include_router(user_router)
api_router.include_router(role_router)
api_router.include_router(institution_router)
api_router.include_router(student_router)
api_router.include_router(employer_router)
api_router.include_router(placement_router)
api_router.include_router(match_recommendation_router)
api_router.include_router(notification_router)
api_router.include_router(audit_log_router)

__all__ = [
    "api_router",
    "user_router",
    "role_router",
    "institution_router",
    "student_router",
    "employer_router",
    "placement_router",
    "match_recommendation_router",
    "notification_router",
    "audit_log_router",
]
