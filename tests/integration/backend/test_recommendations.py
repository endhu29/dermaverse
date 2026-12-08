"""Recommendation endpoint tests."""

from io import BytesIO

from PIL import Image


def setup_analysis(client, headers) -> int:
    buffer = BytesIO()
    Image.new("RGB", (220, 220), (235, 230, 220)).save(buffer, format="JPEG")
    upload = client.post(
        "/api/uploads",
        headers=headers,
        files={"file": ("face.jpg", buffer.getvalue(), "image/jpeg")},
    )
    assert upload.status_code == 201
    created = client.post(
        "/api/analyses",
        headers=headers,
        json={
            "stored_name": upload.json()["stored_name"],
            "skin_type": "dry",
            "concerns": ["dark_spots", "sensitivity"],
        },
    )
    assert created.status_code == 201
    return created.json()["id"]


def test_generate_and_read_recommendation(client, auth_headers):
    analysis_id = setup_analysis(client, auth_headers)

    missing = client.get(f"/api/recommendations/analysis/{analysis_id}", headers=auth_headers)
    assert missing.status_code == 404

    response = client.post(
        f"/api/recommendations/generate/{analysis_id}", headers=auth_headers
    )
    assert response.status_code == 201, response.text
    body = response.json()

    assert body["analysis_id"] == analysis_id
    assert body["source"] == "rules"
    assert len(body["morning_routine"]) >= 4
    assert len(body["night_routine"]) >= 2
    assert "SPF 30+" in " ".join(body["ingredients"] + body["products"])
    assert "not diagnose" in body["disclaimer"].lower()
    assert "selected skin type and concerns" in body["disclaimer"]

    fetched = client.get(f"/api/recommendations/analysis/{analysis_id}", headers=auth_headers)
    assert fetched.status_code == 200
    assert fetched.json()["id"] == body["id"]


def test_recommendation_history_event(client, auth_headers):
    analysis_id = setup_analysis(client, auth_headers)
    client.post(f"/api/recommendations/generate/{analysis_id}", headers=auth_headers)

    history = client.get(f"/api/history/analysis/{analysis_id}", headers=auth_headers)
    events = [item["event"] for item in history.json()["items"]]
    assert "recommendation_generated" in events
