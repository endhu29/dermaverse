"""Authenticated image upload endpoints."""

from fastapi import APIRouter, Depends, File, UploadFile, status
from sqlalchemy.orm import Session

from backend.app.controllers import upload_controller
from backend.app.core.auth import get_current_user
from backend.app.core.database import get_db
from backend.app.models import User
from backend.app.schemas.analysis import UploadResponse

router = APIRouter(prefix="/uploads", tags=["uploads"])


@router.post("", response_model=UploadResponse, status_code=status.HTTP_201_CREATED)
async def upload_image(
    file: UploadFile = File(...),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> UploadResponse:
    data = await file.read()
    return upload_controller.upload_image(
        db, user.id, data, file.filename or "image", file.content_type
    )
