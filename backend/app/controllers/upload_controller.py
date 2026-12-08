"""Upload controllers."""

from sqlalchemy.orm import Session

from backend.app.schemas.analysis import UploadResponse
from backend.app.services import upload_service


def upload_image(db: Session, user_id: int, data: bytes, filename: str, content_type: str | None) -> UploadResponse:
    return UploadResponse.model_validate(
        upload_service.store_upload(user_id, data, filename, content_type)
    )
