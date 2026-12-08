"""Authentication and profile API tests."""

REGISTER = {"email": "user@example.com", "password": "strongpass123", "full_name": "Skin User"}


def test_register_and_duplicate(client):
    response = client.post("/api/auth/register", json=REGISTER)
    assert response.status_code == 201
    assert response.json()["email"] == "user@example.com"
    assert "hashed_password" not in response.json()

    duplicate = client.post("/api/auth/register", json=REGISTER)
    assert duplicate.status_code == 409


def test_login_success_and_failure(client):
    client.post("/api/auth/register", json=REGISTER)

    success = client.post(
        "/api/auth/login", json={"email": REGISTER["email"], "password": REGISTER["password"]}
    )
    assert success.status_code == 200
    body = success.json()
    assert body["token_type"] == "bearer"
    assert body["expires_in"] > 0

    bad = client.post(
        "/api/auth/login", json={"email": REGISTER["email"], "password": "wrong-password"}
    )
    assert bad.status_code == 401


def test_protected_route_requires_token(client):
    assert client.get("/api/auth/me").status_code == 401


def test_me_and_profile_update(client, auth_headers):
    me = client.get("/api/auth/me", headers=auth_headers)
    assert me.status_code == 200

    update = client.put(
        "/api/users/me/profile",
        headers=auth_headers,
        json={"skin_type": "combination", "concerns": ["acne", "dark_spots"], "goals": ["even tone"]},
    )
    assert update.status_code == 200
    assert update.json()["skin_type"] == "combination"

    fetched = client.get("/api/users/me/profile", headers=auth_headers)
    assert fetched.json()["concerns"] == ["acne", "dark_spots"]


def test_profile_rejects_unknown_concern(client, auth_headers):
    response = client.put(
        "/api/users/me/profile", headers=auth_headers, json={"concerns": ["not_a_concern"]}
    )
    assert response.status_code == 422


def test_logout_message(client, auth_headers):
    response = client.post("/api/auth/logout", headers=auth_headers)
    assert response.status_code == 200
    assert "Discard" in response.json()["message"]
