"""Admin access-control and listing tests."""

from backend.app.core.database import SessionLocal
from backend.app.models import User


def promote(email: str) -> None:
    with SessionLocal() as db:
        user = db.query(User).filter(User.email == email).one()
        user.is_admin = True
        db.commit()


def test_non_admin_is_forbidden(client, auth_headers):
    assert client.get("/api/admin/stats", headers=auth_headers).status_code == 403


def test_admin_can_read_all_resources(client, auth_headers):
    promote("test@example.com")

    stats = client.get("/api/admin/stats", headers=auth_headers)
    assert stats.status_code == 200
    assert stats.json()["total_users"] == 1

    users = client.get("/api/admin/users", headers=auth_headers)
    assert users.status_code == 200
    assert users.json()["total"] == 1

    analyses = client.get("/api/admin/analyses", headers=auth_headers)
    assert analyses.status_code == 200
    assert analyses.json()["total"] == 0

    recommendations = client.get("/api/admin/recommendations", headers=auth_headers)
    assert recommendations.status_code == 200
    assert recommendations.json()["total"] == 0
