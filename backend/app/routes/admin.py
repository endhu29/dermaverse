"""Admin-only endpoints."""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from backend.app.controllers import admin_controller
from backend.app.core.auth import get_current_admin
from backend.app.core.database import get_db
from backend.app.models import User
from backend.app.schemas.admin import (
    AdminAnalysisList,
    AdminRecommendationList,
    AdminStats,
    AdminUserList,
)

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/stats", response_model=AdminStats)
def stats(
    admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db),
) -> AdminStats:
    return admin_controller.stats(db)


@router.get("/users", response_model=AdminUserList)
def users(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db),
) -> AdminUserList:
    return admin_controller.users(db, skip, limit)


@router.get("/analyses", response_model=AdminAnalysisList)
def analyses(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db),
) -> AdminAnalysisList:
    return admin_controller.analyses(db, skip, limit)


@router.get("/recommendations", response_model=AdminRecommendationList)
def recommendations(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    admin: User = Depends(get_current_admin),
    db: Session = Depends(get_db),
) -> AdminRecommendationList:
    return admin_controller.recommendations(db, skip, limit)
