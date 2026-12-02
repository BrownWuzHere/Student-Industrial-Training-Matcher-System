from app.service.placement_service import placement_service, PlacementService
from app.controller.base_controller import BaseController

class PlacementController(BaseController[PlacementService]):
    """Controller processing incoming HTTP calls for Placement contracts."""
    def __init__(self):
        super().__init__(placement_service, resource_name="Placement")

placement_controller = PlacementController()
