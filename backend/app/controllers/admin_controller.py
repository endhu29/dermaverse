"""Admin controllers."""

from sqlalchemy.orm import Session

from backend.app.schemas.admin import (
    AdminAnalysisList,
    AdminAnalysisOut,
    AdminRecommendationList,
    AdminStats,
    AdminUserList,
)
from backend.app.schemas.analysis import AnalysisSummary
from backend.app.services import admin_service, analysis_service


def users(db: Session, skip: int, limit: int) -> AdminUserList:
    items, total = admin_service.list_users(db, skip, limit)
    return AdminUserList(items=items, total=total)


def analyses(db: Session, skip: int, limit: int) -> AdminAnalysisList:
    rows, total = admin_service.list_analyses(db, skip, limit)
    output: list[AdminAnalysisOut] = []
    for analysis, email in rows:
        base = AnalysisSummary.model_validate(analysis)
        base.concerns = analysis_service.concern_payload(analysis)
        output.append(AdminAnalysisOut(**base.model_dump(), user_email=email))
    return AdminAnalysisList(items=output, total=total)


def recommendations(db: Session, skip: int, limit: int) -> AdminRecommendationList:
    items, total = admin_service.list_recommendations(db, skip, limit)
    return AdminRecommendationList(items=items, total=total)


def stats(db: Session) -> AdminStats:
    return admin_service.stats(db)
