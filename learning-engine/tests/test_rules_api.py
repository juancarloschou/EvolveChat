"""
Unit tests for prompt rules API (LE2.2 — US3.4).
"""
import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c


def test_get_rules_returns_200_and_list(client: TestClient):
    """GET /rules returns 200 and body has rules array."""
    r = client.get("/rules")
    assert r.status_code == 200
    data = r.json()
    assert "rules" in data
    assert isinstance(data["rules"], list)


def test_post_rules_adds_rule(client: TestClient):
    """POST /rules adds a rule; GET /rules includes it."""
    r = client.post("/rules", json={"rule": "Prefer short answers."})
    assert r.status_code == 201
    r2 = client.get("/rules")
    assert r2.status_code == 200
    rules = r2.json()["rules"]
    assert "Prefer short answers." in rules


def test_health_returns_200(client: TestClient):
    """GET /health returns 200."""
    assert client.get("/health").status_code == 200
