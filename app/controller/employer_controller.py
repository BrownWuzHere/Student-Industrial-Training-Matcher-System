from app.service.employer_service import employer_service, EmployerService
from app.controller.base_controller import BaseController

class EmployerController(BaseController[EmployerService]):
    """Controller processing incoming HTTP calls for Employer profiles."""
    def __init__(self):
        super().__init__(employer_service, resource_name="Employer")

employer_controller = EmployerController()
