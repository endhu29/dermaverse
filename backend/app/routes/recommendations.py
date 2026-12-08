"""Skincare recommendation endpoints."""

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from backend.app.controllers import recommendation_controller
from backend.app.core.auth import get_current_user
from backend.app.core.database import get_db
from backend.app.models import User
from backend.app.schemas.recommendation import RecommendationList, RecommendationOut

router = APIRouter(prefix="/recommendations", tags=["recommendations"])


@router.post(
    "/generate/{analysis_id}", response_model=RecommendationOut, status_code=status.HTTP_201_CREATED
)
def generate(
    analysis_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> RecommendationOut:
    return recommendation_controller.generate(db, user, analysis_id)


@router.get("/analysis/{analysis_id}", response_model=RecommendationOut)
def for_analysis(
    analysis_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> RecommendationOut:
    return recommendation_controller.for_analysis(db, user, analysis_id)


@router.get("/mine", response_model=RecommendationList)
def mine(
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> RecommendationList:
    return recommendation_controller.mine(db, user.id)
