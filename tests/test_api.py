from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "URL Shortener API is running"}


def test_shorten_url():
    response = client.post("/shorten", json={"url": "https://www.google.com"})

    assert response.status_code == 200

    data = response.json()

    assert "short_code" in data
    assert "short_url" in data
    assert len(data["short_code"]) == 6


def test_invalid_url():
    response = client.post("/shorten", json={"url": "not-a-valid-url"})

    assert response.status_code == 422


def test_short_code_not_found():
    response = client.get("/doesnotexist")

    assert response.status_code == 404
    assert response.json() == {"detail": "Short URL not found"}
