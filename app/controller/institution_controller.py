from app.service.institution_service import institution_service, InstitutionService
from app.controller.base_controller import BaseController

class InstitutionController(BaseController[InstitutionService]):
    """Controller processing incoming HTTP calls for Institution resources."""
    def __init__(self):
        super().__init__(institution_service, resource_name="Institution")

institution_controller = InstitutionController()
