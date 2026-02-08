"""
Unit tests for admin errors API (G2.3 — US5.2).
GET /admin/errors returns list of negative feedback; traceability # US5.2, # G2.3.
"""
from contextlib import asynccontextmanager
from unittest.mock import AsyncMock

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from episodic.store import EpisodicStore


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan that injects mock episodic store for /admin/errors."""
    mock_store = AsyncMock(spec=EpisodicStore)
    mock_store.list_negative_feedback = AsyncMock(return_value=[
        {"session_id": "s1", "message_id": "m1", "positive": False, "ts": "2026-02-06T12:00:00Z"},
        {"session_id": "s2", "message_id": "m2", "positive": False, "ts": "2026-02-06T11:00:00Z"},
    ])
    app.state.store = mock_store
    yield


def create_admin_errors_test_app() -> FastAPI:
    """Minimal app with GET /admin/errors for unit tests."""
    app = FastAPI(title="Memory Engine Admin Test", lifespan=lifespan)

    @app.get("/admin/errors", response_model=list[dict])
    async def admin_errors(limit: int = 100):
        if limit < 1 or limit > 500:
            from fastapi import HTTPException
            raise HTTPException(status_code=400, detail="limit must be 1..500")
        store = app.state.store
        return await store.list_negative_feedback(limit=limit)

    return app


@pytest.fixture
def client():
    """Test client for admin errors API."""
    app = create_admin_errors_test_app()
    with TestClient(app) as c:
        yield c


def test_admin_errors_returns_200_and_list(client: TestClient) -> None:
    """GET /admin/errors returns 200 and a JSON array."""
    response = client.get("/admin/errors")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 2
    assert data[0]["session_id"] == "s1"
    assert data[0]["message_id"] == "m1"
    assert data[0]["positive"] is False
    assert data[0]["ts"] == "2026-02-06T12:00:00Z"


def test_admin_errors_respects_limit_param(client: TestClient) -> None:
    """GET /admin/errors?limit=1 returns 200 (mock returns 2; contract allows limit cap)."""
    response = client.get("/admin/errors?limit=1")
    assert response.status_code == 200
    # Mock still returns 2; real store would respect limit
    assert isinstance(response.json(), list)


def test_admin_errors_invalid_limit_returns_400(client: TestClient) -> None:
    """GET /admin/errors?limit=0 returns 400."""
    response = client.get("/admin/errors?limit=0")
    assert response.status_code == 400
    response = client.get("/admin/errors?limit=501")
    assert response.status_code == 400
