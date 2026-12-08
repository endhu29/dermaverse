"""Skin concern catalogue and the analysis-to-concern association."""

from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.core.database import Base


class SkinConcern(Base):
    __tablename__ = "skin_concerns"

    id: Mapped[int] = mapped_column(primary_key=True)
    key: Mapped[str] = mapped_column(String(64), unique=True, index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    description: Mapped[str] = mapped_column(String(255), nullable=False)
    category: Mapped[str] = mapped_column(String(64), nullable=False)

    links: Mapped[list["AnalysisConcern"]] = relationship(
        "AnalysisConcern", back_populates="concern", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<SkinConcern {self.key}>"


class AnalysisConcern(Base):
    """A concern attached to an analysis, with its evidence source."""

    __tablename__ = "analysis_concerns"
    __table_args__ = (UniqueConstraint("analysis_id", "concern_id", "source", name="uq_analysis_concern_source"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    analysis_id: Mapped[int] = mapped_column(ForeignKey("skin_analyses.id", ondelete="CASCADE"), index=True)
    concern_id: Mapped[int] = mapped_column(ForeignKey("skin_concerns.id", ondelete="CASCADE"), index=True)
    source: Mapped[str] = mapped_column(String(32), default="self_reported", nullable=False)
    confidence: Mapped[float | None] = mapped_column(Float, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    analysis: Mapped["SkinAnalysis"] = relationship("SkinAnalysis", back_populates="concern_links")
    concern: Mapped[SkinConcern] = relationship("SkinConcern", back_populates="links")

    def __repr__(self) -> str:
        return f"<AnalysisConcern {self.concern_id} source={self.source}>"
