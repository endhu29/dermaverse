"""Analysis controllers."""

from sqlalchemy.orm import Session

from backend.app.models import SkinAnalysis, User
from backend.app.schemas.analysis import (
    AnalysisCreate,
    AnalysisList,
    AnalysisOut,
    AnalysisSummary,
)
from backend.app.services import analysis_service


def _summary(analysis: SkinAnalysis) -> AnalysisSummary:
    data = AnalysisSummary.model_validate(analysis)
    data.concerns = analysis_service.concern_payload(analysis)
    return data


def create(db: Session, user: User, payload: AnalysisCreate) -> AnalysisOut:
    return detail(db, user, analysis_service.create_analysis(db, user, payload))


def detail(db: Session, user: User, analysis: SkinAnalysis) -> AnalysisOut:
    base = _summary(analysis)
    return AnalysisOut(
        **base.model_dump(),
        image_data_url=analysis_service.image_data_url(user, analysis),
        updated_at=analysis.updated_at,
    )


def list_all(db: Session, user_id: int, skip: int, limit: int) -> AnalysisList:
    items, total = analysis_service.list_analyses(db, user_id, skip, limit)
    return AnalysisList(items=[_summary(item) for item in items], total=total)


def rerun(db: Session, user: User, analysis_id: int) -> AnalysisOut:
    return detail(db, user, analysis_service.rerun_analysis(db, user, analysis_id))
