from app.service.student_service import student_service, StudentService
from app.controller.base_controller import BaseController

class StudentController(BaseController[StudentService]):
    """Controller processing incoming HTTP calls for Student profiles."""
    def __init__(self):
        super().__init__(student_service, resource_name="Student")

student_controller = StudentController()
