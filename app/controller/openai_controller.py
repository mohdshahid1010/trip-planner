from fastapi import APIRouter

from app.models.PromptRequest import PromptRequest
from app.services.openai_service import OpenAIService

router = APIRouter()
service = OpenAIService()

@router.post("/getRecommendations")
def get_recommendations(user_message: PromptRequest):
    return service.call_openai_api(user_message.user_message)


@router.post("/getCompatibilityScore")
def get_compatibility_score(user_message: PromptRequest):
    return service.call_openai_api(user_message.user_message)
