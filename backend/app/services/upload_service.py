"""Secure upload storage and retrieval."""

import base64
import uuid
from pathlib import Path

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from backend.app.core.config import settings
from ai_model.preprocessing import validate_image


class UploadError(HTTPException):
    pass


def _raw_dir() -> Path:
    settings.raw_upload_dir.mkdir(parents=True, exist_ok=True)
    return settings.raw_upload_dir


def _owner_prefix(user_id: int) -> str:
    return f"user_{user_id}_"


def store_upload(
    user_id: int, data: bytes, filename: str, content_type: str | None
) -> dict[str, str | int]:
    validation = validate_image(data, filename, content_type)
    if not validation.ok:
        raise UploadError(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=validation.error)

    stored_name = f"{_owner_prefix(user_id)}{uuid.uuid4().hex}{validation.extension}"
    path = _raw_dir() / stored_name
    path.write_bytes(data)

    return {
        "stored_name": stored_name,
        "original_filename": filename,
        "size_bytes": validation.size_bytes,
        "content_type": content_type or "application/octet-stream",
    }


def resolve_owned_path(user_id: int, stored_name: str) -> Path:
    """Resolve a stored name only if it belongs to the given user."""
    candidate = Path(stored_name).name
    if not candidate.startswith(_owner_prefix(user_id)):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Image not found")

    path = (_raw_dir() / candidate).resolve()
    if path.parent != _raw_dir().resolve() or not path.is_file():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Image not found")
    return path


def read_upload(user_id: int, stored_name: str) -> bytes:
    return resolve_owned_path(user_id, stored_name).read_bytes()


def image_data_url(user_id: int, stored_name: str) -> str:
    path = resolve_owned_path(user_id, stored_name)
    suffix = path.suffix.lower()
    mime = {
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".png": "image/png",
        ".webp": "image/webp",
    }.get(suffix, "application/octet-stream")
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def delete_upload(db: Session, user_id: int, stored_name: str) -> None:
    """Reserved for future cleanup workflows; unused records are kept for history."""
    resolve_owned_path(user_id, stored_name).unlink(missing_ok=True)
