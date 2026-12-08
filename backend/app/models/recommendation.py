"""Generated skincare recommendation model."""

from datetime import datetime
from typing import Any

from sqlalchemy import JSON, DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from backend.app.core.database import Base


class Recommendation(Base):
    __tablename__ = "recommendations"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False)
    analysis_id: Mapped[int] = mapped_column(
        ForeignKey("skin_analyses.id", ondelete="CASCADE"), index=True, nullable=False
    )
    source: Mapped[str] = mapped_column(String(32), default="rules", nullable=False)
    morning_routine: Mapped[list[Any]] = mapped_column(JSON, default=list, nullable=False)
    night_routine: Mapped[list[Any]] = mapped_column(JSON, default=list, nullable=False)
    ingredients: Mapped[list[Any]] = mapped_column(JSON, default=list, nullable=False)
    products: Mapped[list[Any]] = mapped_column(JSON, default=list, nullable=False)
    disclaimer: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    user: Mapped["User"] = relationship("User", back_populates="recommendations")
    analysis: Mapped["SkinAnalysis"] = relationship("SkinAnalysis", back_populates="recommendations")

    def __repr__(self) -> str:
        return f"<Recommendation {self.id} analysis_id={self.analysis_id}>"
