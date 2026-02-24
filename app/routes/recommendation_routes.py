from fastapi import APIRouter, Body

from app.services.recommendation_service import recommend_service

router = APIRouter(
    prefix="/api/v1/recommendations",
    tags=["Recommendations"]
)


@router.post("/")
def get_recommendations(
    description: str = Body(...)
):
    """
    Get top similar ticket resolutions based on description.
    """
    return recommend_service(description)