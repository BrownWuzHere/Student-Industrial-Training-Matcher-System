from app.service.audit_log_service import audit_log_service, AuditLogService
from app.controller.base_controller import BaseController

class AuditLogController(BaseController[AuditLogService]):
    """Controller processing incoming HTTP calls for Compliance Audit Logs."""
    def __init__(self):
        super().__init__(audit_log_service, resource_name="AuditLog")

audit_log_controller = AuditLogController()
