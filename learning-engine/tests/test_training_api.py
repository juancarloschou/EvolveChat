"""
Unit tests for training examples API (LE2.1 — US3.2) and error memory (DX.3).
"""
import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c


def test_post_training_example_returns_201(client: TestClient):
    """POST /training-examples stores example and returns 201."""
    r = client.post(
        "/training-examples",
        json={
            "input_context": "User asked for a plan.",
            "wrong_output": "Generic reply.",
            "desired_output": "Concrete steps.",
        },
    )
    assert r.status_code == 201
    data = r.json()
    assert data.get("added") is True
    assert "ts" in data


def test_get_training_examples_returns_list(client: TestClient):
    """GET /training-examples returns 200 and examples array."""
    r = client.get("/training-examples")
    assert r.status_code == 200
    data = r.json()
    assert "examples" in data
    assert isinstance(data["examples"], list)


def test_post_training_example_then_get_includes_it(client: TestClient):
    """After POST, GET /training-examples includes the new example."""
    payload = {
        "input_context": "Unique context for UT.",
        "wrong_output": "Wrong.",
        "desired_output": "Right.",
    }
    client.post("/training-examples", json=payload)
    r = client.get("/training-examples", params={"limit": 10})
    assert r.status_code == 200
    examples = r.json()["examples"]
    found = any(
        ex.get("input_context") == payload["input_context"] and ex.get("wrong_output") == payload["wrong_output"]
        for ex in examples
    )
    assert found, f"Expected example in list: {examples}"


def test_get_learning_errors_returns_200_and_list(client: TestClient):
    """GET /learning/errors returns 200 and errors array (DX.3)."""
    r = client.get("/learning/errors")
    assert r.status_code == 200
    data = r.json()
    assert "errors" in data
    assert isinstance(data["errors"], list)
