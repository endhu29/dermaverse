"""User and profile schemas."""

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field

from backend.app.schemas.common import ORMModel


class UserOut(ORMModel):
    id: int
    email: str
    full_name: str
    is_admin: bool
    created_at: datetime


class ProfileOut(ORMModel):
    skin_type: str | None = None
    concerns: list[str] = Field(default_factory=list)
    goals: list[str] = Field(default_factory=list)
    allergies: str | None = None
    notes: str | None = None
    updated_at: datetime | None = None


class ProfileUpdate(BaseModel):
    skin_type: str | None = None
    concerns: list[str] = Field(default_factory=list)
    goals: list[str] = Field(default_factory=list)
    allergies: str | None = None
    notes: str | None = None

    def as_dict(self) -> dict[str, Any]:
        return self.model_dump()
