"""User profile controllers."""

from sqlalchemy.orm import Session

from backend.app.models import User
from backend.app.schemas.user import ProfileOut, ProfileUpdate
from backend.app.services import user_service


def get_profile(db: Session, user: User) -> ProfileOut:
    return ProfileOut.model_validate(user_service.get_or_create_profile(db, user))


def update_profile(db: Session, user: User, payload: ProfileUpdate) -> ProfileOut:
    return ProfileOut.model_validate(user_service.update_profile(db, user, payload))
