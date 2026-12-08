"""Skin analysis endpoints."""

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from backend.app.controllers import analysis_controller
from backend.app.core.auth import get_current_user
from backend.app.core.database import get_db
from backend.app.models import User
from backend.app.schemas.analysis import AnalysisCreate, AnalysisList, AnalysisOut
from backend.app.services import analysis_service

router = APIRouter(prefix="/analyses", tags=["analysis"])


@router.post("", response_model=AnalysisOut, status_code=status.HTTP_201_CREATED)
def create_analysis(
    payload: AnalysisCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> AnalysisOut:
    return analysis_controller.create(db, user, payload)


@router.get("", response_model=AnalysisList)
def list_analyses(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> AnalysisList:
    return analysis_controller.list_all(db, user.id, skip, limit)


@router.get("/{analysis_id}", response_model=AnalysisOut)
def get_analysis(
    analysis_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> AnalysisOut:
    analysis = analysis_service.get_analysis(db, user, analysis_id)
    return analysis_controller.detail(db, user, analysis)


@router.post("/{analysis_id}/analyze", response_model=AnalysisOut)
def rerun_analysis(
    analysis_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> AnalysisOut:
    return analysis_controller.rerun(db, user, analysis_id)
