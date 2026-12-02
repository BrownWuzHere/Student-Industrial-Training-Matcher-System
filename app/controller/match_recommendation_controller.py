from app.service.match_recommendation_service import match_recommendation_service, MatchRecommendationService
from app.controller.base_controller import BaseController

class MatchRecommendationController(BaseController[MatchRecommendationService]):
    """Controller processing incoming HTTP calls for Match Recommendations."""
    def __init__(self):
        super().__init__(match_recommendation_service, resource_name="MatchRecommendation")

match_recommendation_controller = MatchRecommendationController()
