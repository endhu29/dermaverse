"""Upload validation for facial images."""

from dataclasses import dataclass
from io import BytesIO
from pathlib import Path

from PIL import Image

from ai_model.config.settings import settings

MIN_DIMENSION = 128


@dataclass(frozen=True)
class ValidationResult:
    ok: bool
    error: str | None = None
    extension: str | None = None
    content_type: str | None = None
    size_bytes: int = 0
    width: int | None = None
    height: int | None = None

    @classmethod
    def failure(cls, message: str) -> "ValidationResult":
        return cls(ok=False, error=message)


def validate_image(data: bytes, filename: str, content_type: str | None = None) -> ValidationResult:
    """Validate type, declared MIME, size, decodability and minimum dimensions."""
    if not data:
        return ValidationResult.failure("The uploaded file is empty.")

    extension = Path(filename or "").suffix.lower()
    if extension not in settings.allowed_extensions:
        allowed = ", ".join(sorted(settings.allowed_extensions))
        return ValidationResult.failure(f"Unsupported file type. Use {allowed}.")

    if content_type and content_type.lower() not in settings.allowed_mime_types:
        return ValidationResult.failure("The file's content type does not match an allowed image type.")

    if len(data) > settings.max_upload_bytes:
        limit = settings.max_upload_bytes // (1024 * 1024)
        return ValidationResult.failure(f"The image is larger than {limit} MB.")

    try:
        with Image.open(BytesIO(data)) as image:
            width, height = image.size
            image.verify()
    except Exception:
        return ValidationResult.failure("We couldn't read that file. Use a valid JPG, PNG, or WEBP image.")

    if width < MIN_DIMENSION or height < MIN_DIMENSION:
        return ValidationResult.failure(
            f"The image is too small. Use an image at least {MIN_DIMENSION} pixels on each side."
        )

    return ValidationResult(
        ok=True,
        extension=extension,
        content_type=content_type,
        size_bytes=len(data),
        width=width,
        height=height,
    )
