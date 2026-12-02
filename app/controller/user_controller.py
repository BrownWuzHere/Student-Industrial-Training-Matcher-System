from app.service.user_service import user_service, UserService
from app.controller.base_controller import BaseController

class UserController(BaseController[UserService]):
    """Controller processing incoming HTTP calls for User resources."""
    def __init__(self):
        super().__init__(user_service, resource_name="User")

user_controller = UserController()
