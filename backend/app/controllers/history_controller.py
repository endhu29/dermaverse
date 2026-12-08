"""History controllers."""

from sqlalchemy.orm import Session

from backend.app.schemas.history import HistoryList
from backend.app.services import history_service


def mine(db: Session, user_id: int, skip: int, limit: int) -> HistoryList:
    items, total = history_service.list_for_user(db, user_id, skip, limit)
    return HistoryList(items=items, total=total)


def for_analysis(db: Session, user_id: int, analysis_id: int) -> HistoryList:
    items, total = history_service.list_for_analysis(db, user_id, analysis_id)
    return HistoryList(items=items, total=total)
