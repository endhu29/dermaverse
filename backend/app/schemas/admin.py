"""Admin dashboard schemas."""

from datetime import datetime

from pydantic import BaseModel

from backend.app.schemas.analysis import AnalysisSummary
from backend.app.schemas.recommendation import RecommendationOut
from backend.app.schemas.user import UserOut


class AdminUserOut(UserOut):
    is_active: bool


class AdminAnalysisOut(AnalysisSummary):
    user_email: str


class AdminUserList(BaseModel):
    items: list[AdminUserOut]
    total: int


class AdminAnalysisList(BaseModel):
    items: list[AdminAnalysisOut]
    total: int


class AdminRecommendationList(BaseModel):
    items: list[RecommendationOut]
    total: int


class AdminStats(BaseModel):
    total_users: int
    total_analyses: int
    total_recommendations: int
    pending_analyses: int
    generated_at: datetime
