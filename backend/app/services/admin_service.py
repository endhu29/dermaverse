"""Administrative read-only queries."""

from datetime import datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from backend.app.models import Recommendation, SkinAnalysis, User
from backend.app.schemas.admin import AdminStats


def list_users(db: Session, skip: int, limit: int) -> tuple[list[User], int]:
    total = db.scalar(select(func.count()).select_from(User)) or 0
    items = list(
        db.scalars(select(User).order_by(User.created_at.desc()).offset(skip).limit(limit)).all()
    )
    return items, total


def list_analyses(db: Session, skip: int, limit: int) -> tuple[list[tuple[SkinAnalysis, str]], int]:
    total = db.scalar(select(func.count()).select_from(SkinAnalysis)) or 0
    rows = db.execute(
        select(SkinAnalysis, User.email)
        .join(User, User.id == SkinAnalysis.user_id)
        .order_by(SkinAnalysis.created_at.desc())
        .offset(skip)
        .limit(limit)
    ).all()
    return [(row[0], row[1]) for row in rows], total


def list_recommendations(db: Session, skip: int, limit: int) -> tuple[list[Recommendation], int]:
    total = db.scalar(select(func.count()).select_from(Recommendation)) or 0
    items = list(
        db.scalars(
            select(Recommendation)
            .order_by(Recommendation.created_at.desc())
            .offset(skip)
            .limit(limit)
        ).all()
    )
    return items, total


def stats(db: Session) -> AdminStats:
    return AdminStats(
        total_users=db.scalar(select(func.count()).select_from(User)) or 0,
        total_analyses=db.scalar(select(func.count()).select_from(SkinAnalysis)) or 0,
        total_recommendations=db.scalar(select(func.count()).select_from(Recommendation)) or 0,
        pending_analyses=db.scalar(
            select(func.count()).select_from(SkinAnalysis).where(SkinAnalysis.status == "pending_model")
        )
        or 0,
        generated_at=datetime.utcnow(),
    )
