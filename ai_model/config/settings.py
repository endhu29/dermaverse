"""Standalone settings for the AI module (no backend dependency)."""

import os
from dataclasses import dataclass
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def _path(name: str, default: str) -> Path:
    value = Path(os.getenv(name, default)).expanduser()
    return value if value.is_absolute() else (PROJECT_ROOT / value).resolve()


def _csv(name: str, default: str) -> set[str]:
    return {item.strip().lower() for item in os.getenv(name, default).split(",") if item.strip()}


@dataclass(frozen=True)
class AISettings:
    input_size: int = int(os.getenv("AI_INPUT_IMAGE_SIZE", "224"))
    confidence_threshold: float = float(os.getenv("AI_CONFIDENCE_THRESHOLD", "0.70"))
    max_upload_bytes: int = int(os.getenv("MAX_UPLOAD_SIZE_MB", "10")) * 1024 * 1024
    allowed_extensions: frozenset[str] = frozenset(
        _csv("ALLOWED_IMAGE_EXTENSIONS", ".jpg,.jpeg,.png,.webp")
    )
    allowed_mime_types: frozenset[str] = frozenset(
        _csv("ALLOWED_IMAGE_MIME_TYPES", "image/jpeg,image/png,image/webp")
    )
    model_path: Path = _path("AI_MODEL_PATH", "./ai_model/saved_models/production")

    @property
    def input_shape(self) -> tuple[int, int, int]:
        return (self.input_size, self.input_size, 3)


settings = AISettings()
