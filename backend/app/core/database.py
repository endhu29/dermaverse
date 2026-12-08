"""SQLAlchemy engine, session factory, and database initialisation."""

from collections.abc import Generator
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from .config import settings

connect_args = {"check_same_thread": False} if settings.database_url.startswith("sqlite") else {}
engine = create_engine(settings.database_url, connect_args=connect_args, pool_pre_ping=True)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, expire_on_commit=False)


class Base(DeclarativeBase):
    """Declarative base shared by all ORM models."""


def get_db() -> Generator:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """Create tables and seed reference data. Safe to call repeatedly."""
    if settings.database_url.startswith("sqlite"):
        raw_path = settings.database_url.removeprefix("sqlite:///")
        Path(raw_path).parent.mkdir(parents=True, exist_ok=True)

    from backend.app.models import Base as ModelBase  # noqa: F401  (registers tables)
    from backend.app.models import SkinConcern
    from database.seed_concerns import CONCERNS

    ModelBase.metadata.create_all(bind=engine)

    with SessionLocal() as db:
        for item in CONCERNS:
            exists = db.query(SkinConcern).filter(SkinConcern.key == item["key"]).first()
            if not exists:
                db.add(SkinConcern(**item))
        db.commit()
