"""Analysis history schemas."""

from datetime import datetime
from typing import Any

from pydantic import BaseModel

from backend.app.schemas.common import ORMModel


class HistoryOut(ORMModel):
    id: int
    analysis_id: int
    event: str
    detail: dict[str, Any]
    created_at: datetime


class HistoryList(BaseModel):
    items: list[HistoryOut]
    total: int
