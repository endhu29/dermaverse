"""Shared pytest fixtures. Environment is configured before the app is imported."""

import os
import tempfile
from pathlib import Path

TEST_DB = Path(tempfile.gettempdir()) / "dermaverse_test.db"

os.environ["ENVIRONMENT"] = "test"
os.environ["DEBUG"] = "false"
os.environ["DATABASE_URL"] = f"sqlite:///{TEST_DB.as_posix()}"
os.environ["JWT_SECRET_KEY"] = "test-jwt-secret-key-not-for-production"
os.environ["SECRET_KEY"] = "test-secret-key-not-for-production"

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from backend.app.core.database import Base, SessionLocal, engine  # noqa: E402
from backend.app.main import app  # noqa: E402
from backend.app.models import SkinConcern  # noqa: E402
from database.seed_concerns import CONCERNS  # noqa: E402


@pytest.fixture()
def client():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        for item in CONCERNS:
            db.add(SkinConcern(**item))
        db.commit()

    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture()
def auth_headers(client):
    response = client.post(
        "/api/auth/register",
        json={"email": "test@example.com", "password": "strongpass123", "full_name": "Test User"},
    )
    assert response.status_code == 201
    login = client.post(
        "/api/auth/login", json={"email": "test@example.com", "password": "strongpass123"}
    )
    assert login.status_code == 200
    return {"Authorization": f"Bearer {login.json()['access_token']}"}
