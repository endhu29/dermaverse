"""User profile business logic."""

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.app.models import SkinConcern, User, UserProfile
from backend.app.schemas.user import ProfileUpdate


def get_or_create_profile(db: Session, user: User) -> UserProfile:
    if user.profile is None:
        user.profile = UserProfile()
        db.add(user.profile)
        db.commit()
        db.refresh(user.profile)
    return user.profile


def update_profile(db: Session, user: User, payload: ProfileUpdate) -> UserProfile:
    profile = get_or_create_profile(db, user)
    data = payload.as_dict()

    if data["concerns"]:
        known = set(db.scalars(select(SkinConcern.key)).all())
        unknown = sorted(set(data["concerns"]) - known)
        if unknown:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"Unknown concerns: {', '.join(unknown)}",
            )

    for field, value in data.items():
        setattr(profile, field, value)
    db.commit()
    db.refresh(profile)
    return profile
