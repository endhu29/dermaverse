"""Public reference data for concern and skin-type pickers."""

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.core.database import get_db
from backend.app.models import SkinConcern
from database.seed_concerns import SKIN_TYPES

router = APIRouter(prefix="/concerns", tags=["analysis"])


@router.get("")
def list_concerns(db: Session = Depends(get_db)) -> dict:
    concerns = db.scalars(select(SkinConcern).order_by(SkinConcern.name)).all()
    return {
        "concerns": [
            {"key": item.key, "name": item.name, "description": item.description}
            for item in concerns
        ],
        "skin_types": SKIN_TYPES,
    }
