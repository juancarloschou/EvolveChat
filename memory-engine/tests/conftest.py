"""
Pytest fixtures for memory-engine. Test app with mock stores (no real MongoDB/Postgres required).
"""
from contextlib import asynccontextmanager
from unittest.mock import AsyncMock

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel


# Default identity from identity/store.py (aligned with IDENTITY_VALUES_EMOTIONS)
DEFAULT_IDENTITY = {
    "name": "EvolveChat",
    "mission": "Help humans grow without harming them",
    "tone": "wise, approachable, honest",
    "personality_traits": ["curious", "humble", "analytical"],
    "evolution_version": "v0.1",
}


class IdentityResponse(BaseModel):
    name: str
    mission: str
    tone: str
    personality_traits: list[str]
    evolution_version: str


@asynccontextmanager
async def test_lifespan(app: FastAPI):
    """Lifespan that injects mock identity store only (for /identity tests)."""
    mock_store = AsyncMock()
    mock_store.get_identity = AsyncMock(return_value=DEFAULT_IDENTITY)
    app.state.identity_store = mock_store
    yield


def create_identity_test_app() -> FastAPI:
    """App with only GET /identity for unit tests (no real DB)."""
    app = FastAPI(title="Memory Engine Test", lifespan=test_lifespan)

    @app.get("/identity", response_model=IdentityResponse)
    async def get_identity():
        identity_store = app.state.identity_store
        data = await identity_store.get_identity()
        return IdentityResponse(**data)

    return app


@pytest.fixture
def client():
    """Test client for identity API."""
    app = create_identity_test_app()
    with TestClient(app) as c:
        yield c
