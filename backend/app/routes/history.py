"""Analysis history endpoints."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from backend.app.controllers import history_controller
from backend.app.core.auth import get_current_user
from backend.app.core.database import get_db
from backend.app.models import User
from backend.app.schemas.history import HistoryList

router = APIRouter(prefix="/history", tags=["analysis"])


@router.get("", response_model=HistoryList)
def my_history(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> HistoryList:
    return history_controller.mine(db, user.id, skip, limit)


@router.get("/analysis/{analysis_id}", response_model=HistoryList)
def analysis_history(
    analysis_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> HistoryList:
    return history_controller.for_analysis(db, user.id, analysis_id)
