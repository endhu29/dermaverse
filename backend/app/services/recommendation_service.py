"""Persistence layer for generated routines."""

from fastapi import HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from backend.app.models import Recommendation, SkinAnalysis, User
from backend.app.services import analysis_service, history_service
from backend.app.services.recommendation_engine import build_recommendation


def _basis(analysis: SkinAnalysis, user: User) -> tuple[str, str]:
    sources = {link.source for link in analysis.concern_links}
    if "model" in sources:
        evidence = "image analysis and your profile"
    elif analysis.skin_type_source == "self_reported" or sources:
        evidence = "selected skin type and concerns"
    elif user.profile and (user.profile.skin_type or user.profile.concerns):
        evidence = "saved profile details"
    else:
        evidence = "a simple default routine"

    concerns = [link.concern.key for link in analysis.concern_links]
    if not concerns and user.profile:
        concerns = list(user.profile.concerns or [])
    skin_type = analysis.skin_type or (user.profile.skin_type if user.profile else None)
    return skin_type or "unknown", concerns or [], evidence


def generate(db: Session, user: User, analysis_id: int) -> Recommendation:
    analysis = analysis_service.get_analysis(db, user, analysis_id)
    skin_type, concerns, evidence = _basis(analysis, user)
    payload = build_recommendation(skin_type, concerns, evidence)

    recommendation = Recommendation(
        user_id=user.id,
        analysis_id=analysis.id,
        source="rules",
        **payload,
    )
    db.add(recommendation)
    db.commit()
    history_service.record_event(
        db,
        user.id,
        analysis.id,
        "recommendation_generated",
        {"recommendation_id": recommendation.id, "skin_type": skin_type, "concerns": concerns},
    )
    db.commit()
    db.refresh(recommendation)
    return recommendation


def get_for_analysis(db: Session, user: User, analysis_id: int) -> Recommendation:
    analysis_service.get_analysis(db, user, analysis_id)
    recommendation = db.scalar(
        select(Recommendation)
        .where(Recommendation.analysis_id == analysis_id, Recommendation.user_id == user.id)
        .order_by(Recommendation.created_at.desc())
    )
    if recommendation is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No recommendation yet")
    return recommendation


def list_for_user(db: Session, user_id: int) -> tuple[list[Recommendation], int]:
    items = list(
        db.scalars(
            select(Recommendation)
            .where(Recommendation.user_id == user_id)
            .order_by(Recommendation.created_at.desc())
        ).all()
    )
    return items, len(items)
