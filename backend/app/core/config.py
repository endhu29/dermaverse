"""Application settings loaded from environment variables / .env."""

from functools import lru_cache
from pathlib import Path

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[3]


def _resolve_project_path(value: str | Path) -> Path:
    path = Path(value).expanduser()
    return path if path.is_absolute() else (PROJECT_ROOT / path).resolve()


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(PROJECT_ROOT / ".env"),
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = "Dermaverse"
    environment: str = "development"
    debug: bool = True
    log_level: str = "INFO"
    backend_host: str = "127.0.0.1"
    backend_port: int = 8000

    secret_key: str = "dev-only-change-me"
    jwt_secret_key: str = "dev-only-change-me-too"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7
    bcrypt_rounds: int = 12

    database_url: str = "sqlite:///./database/dermaverse.db"

    upload_dir: Path = Path("./uploads")
    raw_upload_dir: Path = Path("./uploads/raw")
    processed_upload_dir: Path = Path("./uploads/processed")
    max_upload_size_mb: int = 10
    allowed_image_extensions: str = ".jpg,.jpeg,.png,.webp"
    allowed_image_mime_types: str = "image/jpeg,image/png,image/webp"

    ai_model_dir: Path = Path("./ai_model")
    ai_model_path: Path = Path("./ai_model/saved_models/production")
    ai_confidence_threshold: float = 0.70
    ai_input_image_size: int = 224

    frontend_origin: str = "http://127.0.0.1:5173"
    vite_api_base_url: str = "/api"
    vite_app_name: str = "Dermaverse"

    @field_validator("database_url", mode="before")
    @classmethod
    def normalise_sqlite_path(cls, value: str) -> str:
        prefix = "sqlite:///"
        if isinstance(value, str) and value.startswith(prefix):
            raw = value[len(prefix) :]
            if raw and not raw.startswith("/") and ":" not in raw.split("/")[0]:
                return prefix + _resolve_project_path(raw).as_posix()
            if raw.startswith("./"):
                return prefix + _resolve_project_path(raw).as_posix()
        return value

    @field_validator(
        "upload_dir",
        "raw_upload_dir",
        "processed_upload_dir",
        "ai_model_dir",
        "ai_model_path",
        mode="before",
    )
    @classmethod
    def resolve_paths(cls, value: str | Path) -> Path:
        return _resolve_project_path(value)

    @property
    def allowed_extensions(self) -> set[str]:
        return {item.strip().lower() for item in self.allowed_image_extensions.split(",") if item.strip()}

    @property
    def allowed_mime_types(self) -> set[str]:
        return {item.strip().lower() for item in self.allowed_image_mime_types.split(",") if item.strip()}

    @property
    def max_upload_bytes(self) -> int:
        return self.max_upload_size_mb * 1024 * 1024


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
