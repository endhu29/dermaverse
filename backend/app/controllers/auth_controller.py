"""Auth controllers: translate HTTP input into service calls."""

from sqlalchemy.orm import Session

from backend.app.core.security import create_access_token
from backend.app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse
from backend.app.schemas.common import MessageResponse
from backend.app.schemas.user import UserOut
from backend.app.services import auth_service


def register(db: Session, payload: RegisterRequest) -> UserOut:
    user = auth_service.register_user(db, payload)
    return UserOut.model_validate(user)


def login(db: Session, payload: LoginRequest) -> TokenResponse:
    user = auth_service.authenticate_user(db, payload)
    token, expires_in = create_access_token(str(user.id), {"email": user.email})
    return TokenResponse(access_token=token, expires_in=expires_in, user=UserOut.model_validate(user))


def logout() -> MessageResponse:
    return MessageResponse(message="Signed out. Discard the access token on this device.")
