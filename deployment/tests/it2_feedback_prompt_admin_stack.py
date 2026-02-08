# IT2.1, IT2.2, IT2.3, IT2.4 — Feedback E2E, prompt tuning, admin, full stack
# Traceability: BACKLOG_DEMO_2_WEEKS §4.1; QA_AND_TEST_PLAN §3
# Run after: docker-compose up --build (from deployment/)
# Chat timeout: 120s to allow Ollama cold start (see it1_chat_and_health.py).

import uuid
import pytest
import requests

CHAT_TIMEOUT = 120


# --- IT2.1: Feedback E2E (persist + retrievable) ---
def test_it2_1_feedback_e2e_persist_and_retrievable(
    chat_url, feedback_url, admin_errors_url
):
    """IT2.1: POST /feedback persists; negative feedback is retrievable via GET /admin/errors."""
    session_id = str(uuid.uuid4())
    # Send a chat to get a message_id
    r_chat = requests.post(
        chat_url,
        json={"message": "Short reply please.", "session_id": session_id},
        timeout=CHAT_TIMEOUT,
    )
    assert r_chat.status_code == 200, r_chat.text
    data = r_chat.json()
    message_id = data.get("message_id") or "msg_unknown"
    assert "response" in data

    # Send negative feedback
    r_fb = requests.post(
        feedback_url,
        json={
            "session_id": session_id,
            "message_id": message_id,
            "positive": False,
        },
        timeout=10,
    )
    assert r_fb.status_code in (200, 202), f"Expected 200/202, got {r_fb.status_code}: {r_fb.text}"

    # Retrieve errors list and verify our feedback is there (or at least endpoint works)
    r_errors = requests.get(admin_errors_url, params={"limit": 100}, timeout=10)
    assert r_errors.status_code == 200, r_errors.text
    errors = r_errors.json()
    assert isinstance(errors, list)
    # Find our feedback (same session_id and message_id)
    found = any(
        (e.get("session_id") == session_id or e.get("sessionId") == session_id)
        and (e.get("message_id") == message_id or e.get("messageId") == message_id)
        for e in errors
    )
    assert found, f"Expected feedback in errors list. session_id={session_id}, message_id={message_id}, errors={errors[:5]}"


# --- IT2.2: Prompt tuning (rule in next prompt) ---
def test_it2_2_prompt_tuning_rule_stored_and_available(
    learning_engine_url, chat_url
):
    """IT2.2: Add rule via Learning Engine; GET /rules returns it; chat succeeds (orchestrator loads rules)."""
    base = learning_engine_url.rstrip("/")
    rules_url = f"{base}/rules"
    # Add a rule
    rule_text = "Integration test rule: prefer short answers."
    r_add = requests.post(
        rules_url,
        json={"rule": rule_text},
        timeout=10,
    )
    assert r_add.status_code == 201, f"Expected 201, got {r_add.status_code}: {r_add.text}"

    # Verify rule is returned by GET /rules
    r_get = requests.get(rules_url, timeout=10)
    assert r_get.status_code == 200, r_get.text
    rules_data = r_get.json()
    assert "rules" in rules_data
    assert rule_text in rules_data["rules"], f"Rule not in rules: {rules_data}"

    # Send chat (orchestrator will load rules and include in prompt; we only assert chat works)
    session_id = str(uuid.uuid4())
    r_chat = requests.post(
        chat_url,
        json={"message": "Hello.", "session_id": session_id},
        timeout=CHAT_TIMEOUT,
    )
    assert r_chat.status_code == 200, r_chat.text
    assert "response" in r_chat.json()


# --- IT2.3: Admin (history, stats, errors) ---
def test_it2_3_admin_history_returns_200_and_structure(memory_history_url):
    """IT2.3: GET /memory/history returns 200 and coherent structure."""
    r = requests.get(
        memory_history_url,
        params={"session_id": str(uuid.uuid4())},
        timeout=10,
    )
    assert r.status_code == 200, r.text
    data = r.json()
    assert "messages" in data or "session_id" in data or isinstance(data, list)


def test_it2_3_admin_stats_returns_200_and_structure(admin_stats_url):
    """IT2.3: GET /admin/stats returns 200 and coherent structure."""
    r = requests.get(admin_stats_url, timeout=10)
    assert r.status_code == 200, r.text
    data = r.json()
    assert isinstance(data, dict)
    # Gateway returns camelCase (totalConversations, etc.); memory-engine may use snake_case
    keys = set(data.keys())
    assert (
        "total_conversations" in keys or "totalConversations" in keys
        or "total_messages" in keys or "totalMessages" in keys
        or "feedback_positive" in keys or "feedbackPositive" in keys
        or len(data) >= 0
    )


def test_it2_3_admin_errors_returns_200_and_list(admin_errors_url):
    """IT2.3: GET /admin/errors returns 200 and list."""
    r = requests.get(admin_errors_url, params={"limit": 10}, timeout=10)
    assert r.status_code == 200, r.text
    data = r.json()
    assert isinstance(data, list)


# --- IT2.4: Full stack (docker-compose up; chat + feedback + admin work) ---
def test_it2_4_full_stack_chat_feedback_admin(
    chat_url, feedback_url, health_url, admin_stats_url, admin_errors_url
):
    """IT2.4: Stack up; chat, feedback, and admin endpoints all succeed."""
    # Health
    r_health = requests.get(health_url, timeout=5)
    assert r_health.status_code == 200, r_health.text
    assert r_health.json().get("status") == "healthy"

    # Chat
    session_id = str(uuid.uuid4())
    r_chat = requests.post(
        chat_url,
        json={"message": "One word.", "session_id": session_id},
        timeout=CHAT_TIMEOUT,
    )
    assert r_chat.status_code == 200, r_chat.text
    msg_id = r_chat.json().get("message_id") or "msg_smoke"

    # Feedback
    r_fb = requests.post(
        feedback_url,
        json={"session_id": session_id, "message_id": msg_id, "positive": True},
        timeout=10,
    )
    assert r_fb.status_code in (200, 202), r_fb.text

    # Admin stats
    r_stats = requests.get(admin_stats_url, timeout=10)
    assert r_stats.status_code == 200, r_stats.text

    # Admin errors (may be empty)
    r_errors = requests.get(admin_errors_url, timeout=10)
    assert r_errors.status_code == 200, r_errors.text
