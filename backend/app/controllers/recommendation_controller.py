"""Recommendation controllers."""

from sqlalchemy.orm import Session

from backend.app.models import User
from backend.app.schemas.recommendation import RecommendationList, RecommendationOut
from backend.app.services import recommendation_service


def generate(db: Session, user: User, analysis_id: int) -> RecommendationOut:
    return RecommendationOut.model_validate(recommendation_service.generate(db, user, analysis_id))


def for_analysis(db: Session, user: User, analysis_id: int) -> RecommendationOut:
    return RecommendationOut.model_validate(
        recommendation_service.get_for_analysis(db, user, analysis_id)
    )


def mine(db: Session, user_id: int) -> RecommendationList:
    items, total = recommendation_service.list_for_user(db, user_id)
    return RecommendationList(items=items, total=total)
