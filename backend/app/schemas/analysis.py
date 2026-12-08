"""Skin analysis and upload schemas."""

from datetime import datetime

from pydantic import BaseModel, Field

from backend.app.schemas.common import ORMModel


class UploadResponse(BaseModel):
    stored_name: str
    original_filename: str
    size_bytes: int
    content_type: str


class ConcernOut(BaseModel):
    key: str
    name: str
    source: str
    confidence: float | None = None


class AnalysisCreate(BaseModel):
    stored_name: str = Field(min_length=4, max_length=255)
    original_filename: str | None = Field(default=None, max_length=255)
    skin_type: str | None = Field(default=None, max_length=50)
    concerns: list[str] = Field(default_factory=list)
    notes: str | None = Field(default=None, max_length=2000)


class AnalysisSummary(ORMModel):
    id: int
    status: str
    model_status: str | None = None
    skin_type: str | None = None
    skin_type_source: str | None = None
    summary: str | None = None
    image_filename: str
    created_at: datetime
    completed_at: datetime | None = None
    concerns: list[ConcernOut] = Field(default_factory=list)


class AnalysisOut(AnalysisSummary):
    image_data_url: str | None = None
    updated_at: datetime | None = None


class AnalysisList(BaseModel):
    items: list[AnalysisSummary]
    total: int
