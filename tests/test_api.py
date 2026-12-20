from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_returns_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_greeting_returns_json() -> None:
    response = client.get("/api/v1/greeting/Ada%20Lovelace")

    assert response.status_code == 200
    assert response.json() == {"message": "Hello, Ada Lovelace!"}
