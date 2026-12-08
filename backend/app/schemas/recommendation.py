"""Recommendation schemas."""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field

from backend.app.schemas.common import ORMModel


class RoutineStep(BaseModel):
    step: int
    name: str
    detail: str
    tip: str | None = None


class RecommendationOut(ORMModel):
    id: int
    analysis_id: int
    source: str
    morning_routine: list[RoutineStep]
    night_routine: list[RoutineStep]
    ingredients: list[str]
    products: list[str]
    disclaimer: str
    created_at: datetime


class RecommendationList(BaseModel):
    items: list[RecommendationOut]
    total: int
