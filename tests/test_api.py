import pytest
from fastapi.testclient import TestClient

import main


@pytest.fixture
def client():
    return TestClient(main.app)


def test_health_endpoint_returns_service_status(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert isinstance(payload["llm_enabled"], bool)


def test_cities_endpoint_returns_registered_cities(client):
    response = client.get("/api/cities")
    assert response.status_code == 200
    payload = response.json()
    assert len(payload) == 5
    assert {city["id"] for city in payload} == set(main.cities.CITIES)


def test_unknown_city_is_rejected_before_orchestration(client):
    response = client.get("/api/city/not-a-city/overview")
    assert response.status_code == 404
    assert "Unknown city" in response.json()["detail"]


def test_unknown_zone_is_rejected_before_orchestration(client):
    response = client.get("/api/city/delhi/zone/not-a-zone/attribution")
    assert response.status_code == 404
    assert "Unknown zone" in response.json()["detail"]


def test_valid_zone_endpoint_delegates_to_orchestrator(client, monkeypatch):
    expected = {"zone": "Anand Vihar", "aqi": 123, "trace": []}
    monkeypatch.setattr(main.orchestrator, "zone_attribution", lambda city, zone: expected)

    response = client.get("/api/city/delhi/zone/Anand%20Vihar/attribution")
    assert response.status_code == 200
    assert response.json() == expected
