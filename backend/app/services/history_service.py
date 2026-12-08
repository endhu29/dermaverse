"""Analysis history logging and queries."""

from typing import Any

from fastapi import HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from backend.app.models import AnalysisHistory, SkinAnalysis


def record_event(
    db: Session, user_id: int, analysis_id: int, event: str, detail: dict[str, Any] | None = None
) -> AnalysisHistory:
    entry = AnalysisHistory(
        user_id=user_id,
        analysis_id=analysis_id,
        event=event,
        detail=detail or {},
    )
    db.add(entry)
    return entry


def list_for_user(db: Session, user_id: int, skip: int = 0, limit: int = 50) -> tuple[list[AnalysisHistory], int]:
    total = db.scalar(
        select(func.count()).select_from(AnalysisHistory).where(AnalysisHistory.user_id == user_id)
    ) or 0
    items = list(
        db.scalars(
            select(AnalysisHistory)
            .where(AnalysisHistory.user_id == user_id)
            .order_by(AnalysisHistory.created_at.desc())
            .offset(skip)
            .limit(limit)
        ).all()
    )
    return items, total


def list_for_analysis(
    db: Session, user_id: int, analysis_id: int
) -> tuple[list[AnalysisHistory], int]:
    analysis = db.get(SkinAnalysis, analysis_id)
    if analysis is None or analysis.user_id != user_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Analysis not found")
    items = list(
        db.scalars(
            select(AnalysisHistory)
            .where(AnalysisHistory.analysis_id == analysis_id)
            .order_by(AnalysisHistory.created_at.asc())
        ).all()
    )
    return items, len(items)
