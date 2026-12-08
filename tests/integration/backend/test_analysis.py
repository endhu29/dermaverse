"""Upload, analysis, and history integration tests."""

from io import BytesIO

from PIL import Image


def image_bytes() -> bytes:
    buffer = BytesIO()
    Image.new("RGB", (220, 220), (238, 228, 214)).save(buffer, format="JPEG")
    return buffer.getvalue()


def upload(client, headers) -> str:
    response = client.post(
        "/api/uploads",
        headers=headers,
        files={"file": ("face.jpg", image_bytes(), "image/jpeg")},
    )
    assert response.status_code == 201, response.text
    return response.json()["stored_name"]


def test_upload_rejects_invalid_extension(client, auth_headers):
    response = client.post(
        "/api/uploads",
        headers=auth_headers,
        files={"file": ("notes.txt", b"not an image", "text/plain")},
    )
    assert response.status_code == 422


def test_create_analysis_and_history(client, auth_headers):
    stored_name = upload(client, auth_headers)

    response = client.post(
        "/api/analyses",
        headers=auth_headers,
        json={
            "stored_name": stored_name,
            "original_filename": "face.jpg",
            "skin_type": "combination",
            "concerns": ["acne", "dark_spots"],
            "notes": "Test note",
        },
    )
    assert response.status_code == 201, response.text
    body = response.json()
    analysis_id = body["id"]

    assert body["status"] == "pending_model"
    assert body["model_status"] == "pending_model"
    assert body["summary"]
    assert body["skin_type"] == "combination"
    assert body["skin_type_source"] == "self_reported"
    assert "unavailable" in body["summary"].lower()
    assert len(body["concerns"]) == 2
    assert all(item["source"] == "self_reported" for item in body["concerns"])
    assert body["image_data_url"].startswith("data:image/jpeg;base64,")

    history = client.get(f"/api/history/analysis/{analysis_id}", headers=auth_headers)
    assert history.status_code == 200
    events = [item["event"] for item in history.json()["items"]]
    assert "created" in events
    assert "analysis_run" in events


def test_analysis_requires_owned_image(client, auth_headers):
    response = client.post(
        "/api/analyses",
        headers=auth_headers,
        json={"stored_name": "user_999_fake.jpg"},
    )
    assert response.status_code == 404


def test_user_cannot_read_another_users_analysis(client, auth_headers):
    stored_name = upload(client, auth_headers)
    created = client.post(
        "/api/analyses",
        headers=auth_headers,
        json={"stored_name": stored_name, "concerns": ["acne"]},
    )
    analysis_id = created.json()["id"]

    client.post(
        "/api/auth/register",
        json={"email": "other@example.com", "password": "strongpass123", "full_name": "Other User"},
    )
    login = client.post(
        "/api/auth/login", json={"email": "other@example.com", "password": "strongpass123"}
    )
    other_headers = {"Authorization": f"Bearer {login.json()['access_token']}"}

    assert client.get(f"/api/analyses/{analysis_id}", headers=other_headers).status_code == 404


def test_rerun_analysis(client, auth_headers):
    stored_name = upload(client, auth_headers)
    created = client.post(
        "/api/analyses", headers=auth_headers, json={"stored_name": stored_name}
    )
    analysis_id = created.json()["id"]

    rerun = client.post(f"/api/analyses/{analysis_id}/analyze", headers=auth_headers)
    assert rerun.status_code == 200
    assert rerun.json()["status"] == "pending_model"
