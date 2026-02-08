"""
Unit tests for identity API (M1.2 — US2.3, US4.1).
GET /identity returns current bot identity; traceability # US2.3, # US4.1.
"""
from fastapi.testclient import TestClient

from .conftest import DEFAULT_IDENTITY, create_identity_test_app


def test_get_identity_returns_200_and_schema(client: TestClient) -> None:
    """GET /identity returns 200 and body has name, mission, tone, personality_traits, evolution_version."""
    response = client.get("/identity")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == DEFAULT_IDENTITY["name"]
    assert data["mission"] == DEFAULT_IDENTITY["mission"]
    assert data["tone"] == DEFAULT_IDENTITY["tone"]
    assert data["personality_traits"] == DEFAULT_IDENTITY["personality_traits"]
    assert data["evolution_version"] == DEFAULT_IDENTITY["evolution_version"]


def test_get_identity_response_shape(client: TestClient) -> None:
    """GET /identity response has required fields only (API contract)."""
    response = client.get("/identity")
    assert response.status_code == 200
    data = response.json()
    required = {"name", "mission", "tone", "personality_traits", "evolution_version"}
    assert set(data.keys()) == required
    assert isinstance(data["personality_traits"], list)
    assert all(isinstance(t, str) for t in data["personality_traits"])


def test_identity_app_without_client() -> None:
    """Create test app and call GET /identity (no fixture)."""
    app = create_identity_test_app()
    with TestClient(app) as c:
        r = c.get("/identity")
    assert r.status_code == 200
    assert r.json()["name"] == "EvolveChat"
