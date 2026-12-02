from app.service.role_service import role_service, RoleService
from app.controller.base_controller import BaseController

class RoleController(BaseController[RoleService]):
    """Controller processing incoming HTTP calls for Role resources."""
    def __init__(self):
        super().__init__(role_service, resource_name="Role")

role_controller = RoleController()
