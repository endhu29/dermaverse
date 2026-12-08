"""Skin analysis creation, inference execution, and querying."""

from dataclasses import asdict
from datetime import datetime

from fastapi import HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ai_model.inference import pipeline
from backend.app.core.config import settings
from backend.app.models import AnalysisConcern, SkinAnalysis, SkinConcern, User
from backend.app.schemas.analysis import AnalysisCreate, ConcernOut
from backend.app.services import history_service, upload_service
from database.seed_concerns import SKIN_TYPES


def _validate_skin_type(value: str | None) -> str | None:
    if value is None:
        return None
    normalised = value.strip().lower()
    if normalised not in SKIN_TYPES:
        allowed = ", ".join(SKIN_TYPES)
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Unknown skin type. Use one of: {allowed}.",
        )
    return normalised


def _resolve_concerns(db: Session, keys: list[str]) -> list[SkinConcern]:
    if not keys:
        return []
    unique = list(dict.fromkeys(key.strip().lower() for key in keys))
    found = list(db.scalars(select(SkinConcern).where(SkinConcern.key.in_(unique))).all())
    by_key = {item.key: item for item in found}
    unknown = [key for key in unique if key not in by_key]
    if unknown:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Unknown concerns: {', '.join(unknown)}",
        )
    return [by_key[key] for key in unique]


def concern_payload(analysis: SkinAnalysis) -> list[ConcernOut]:
    return [
        ConcernOut(
            key=link.concern.key,
            name=link.concern.name,
            source=link.source,
            confidence=link.confidence,
        )
        for link in analysis.concern_links
    ]


def _run_pipeline(db: Session, analysis: SkinAnalysis, user: User) -> SkinAnalysis:
    try:
        image_bytes = upload_service.read_upload(user.id, analysis.stored_name)
    except HTTPException:
        analysis.status = "image_missing"
        analysis.model_status = "unavailable"
        analysis.summary = "The saved image could not be found for analysis."
        db.commit()
        return analysis

    try:
        output = pipeline.run(image_bytes, analysis.image_filename)
    except ValueError as exc:
        analysis.status = "invalid_image"
        analysis.model_status = "unavailable"
        analysis.summary = str(exc)
        history_service.record_event(
            db, user.id, analysis.id, "validation_failed", {"reason": str(exc)}
        )
        db.commit()
        return analysis

    analysis.status = output.status
    analysis.model_status = output.model_status
    analysis.summary = output.summary
    analysis.completed_at = datetime.utcnow()

    if output.skin_type:
        analysis.skin_type = output.skin_type
        analysis.skin_type_source = "model"

    history_service.record_event(
        db,
        user.id,
        analysis.id,
        "analysis_run",
        {
            "model_status": output.model_status,
            "modules": [asdict(module) for module in output.modules],
            "technical": output.technical,
        },
    )
    db.commit()
    db.refresh(analysis)
    return analysis


def create_analysis(db: Session, user: User, payload: AnalysisCreate) -> SkinAnalysis:
    upload_service.resolve_owned_path(user.id, payload.stored_name)

    skin_type = _validate_skin_type(payload.skin_type)
    concerns = _resolve_concerns(db, payload.concerns)

    analysis = SkinAnalysis(
        user_id=user.id,
        stored_name=payload.stored_name,
        image_filename=payload.original_filename or payload.stored_name,
        status="uploaded",
        skin_type=skin_type,
        skin_type_source="self_reported" if skin_type else None,
        notes=payload.notes,
    )
    for concern in concerns:
        analysis.concern_links.append(
            AnalysisConcern(concern_id=concern.id, source="self_reported")
        )
    db.add(analysis)
    db.commit()
    history_service.record_event(
        db,
        user.id,
        analysis.id,
        "created",
        {"skin_type": skin_type, "concerns": [item.key for item in concerns]},
    )
    db.commit()

    return _run_pipeline(db, analysis, user)


def rerun_analysis(db: Session, user: User, analysis_id: int) -> SkinAnalysis:
    analysis = get_analysis(db, user, analysis_id)
    return _run_pipeline(db, analysis, user)


def list_analyses(db: Session, user_id: int, skip: int = 0, limit: int = 50) -> tuple[list[SkinAnalysis], int]:
    total = db.scalar(
        select(func.count()).select_from(SkinAnalysis).where(SkinAnalysis.user_id == user_id)
    ) or 0
    items = list(
        db.scalars(
            select(SkinAnalysis)
            .where(SkinAnalysis.user_id == user_id)
            .order_by(SkinAnalysis.created_at.desc())
            .offset(skip)
            .limit(limit)
        ).all()
    )
    return items, total


def get_analysis(db: Session, user: User, analysis_id: int) -> SkinAnalysis:
    analysis = db.get(SkinAnalysis, analysis_id)
    if analysis is None or analysis.user_id != user.id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Analysis not found")
    return analysis


def image_data_url(user: User, analysis: SkinAnalysis) -> str:
    return upload_service.image_data_url(user.id, analysis.stored_name)


def model_status_label() -> str:
    return f"Model artifacts: {settings.ai_model_path}"
