# IT1.1, IT1.2, IT1.3 — E2E chat, memory in chat, health
# Traceability: BACKLOG_DEMO_2_WEEKS §4.1; QA_AND_TEST_PLAN §3, §6.1, §6.3
# Run after: docker-compose up --build (from deployment/)
# Chat timeout: 120s to allow Ollama cold start (first inference can take 60s+).

import uuid
import pytest
import requests

CHAT_TIMEOUT = 120  # First LLM inference (cold start) may exceed 30s


# --- IT1.1: Chat E2E (Frontend → Gateway → Orchestrator → LLM) ---
def test_it1_1_chat_e2e_returns_200_and_response_text(chat_url):
    """IT1.1: POST /chat returns 200 and response body contains reply text."""
    session_id = str(uuid.uuid4())
    resp = requests.post(
        chat_url,
        json={"message": "Hello, say one short word.", "session_id": session_id},
        timeout=CHAT_TIMEOUT,
    )
    assert resp.status_code == 200, f"Expected 200, got {resp.status_code}: {resp.text}"
    data = resp.json()
    assert "response" in data
    assert isinstance(data["response"], str)
    assert len(data["response"].strip()) > 0
    assert data.get("session_id") == session_id


# --- IT1.2: Memory in chat (2 turns, context + stored) ---
def test_it1_2_memory_in_chat_two_turns_same_session(chat_url):
    """IT1.2: After 2 turns with same session_id, second response is received and context is used."""
    session_id = str(uuid.uuid4())
    # First turn (may trigger Ollama cold start)
    r1 = requests.post(
        chat_url,
        json={"message": "Remember the number 42.", "session_id": session_id},
        timeout=CHAT_TIMEOUT,
    )
    assert r1.status_code == 200, r1.text
    # Second turn — we only assert that we get a valid response (full context check would need Memory API)
    r2 = requests.post(
        chat_url,
        json={"message": "What number did I ask you to remember?", "session_id": session_id},
        timeout=CHAT_TIMEOUT,
    )
    assert r2.status_code == 200, r2.text
    data = r2.json()
    assert "response" in data and isinstance(data["response"], str)
    assert data.get("session_id") == session_id


# --- IT1.3: Health (Gateway, Orchestrator) ---
def test_it1_3_health_returns_200(health_url):
    """IT1.3: GET /health returns 200."""
    resp = requests.get(health_url, timeout=5)
    assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
    data = resp.json()
    assert data.get("status") == "healthy"
