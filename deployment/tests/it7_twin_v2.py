# IT7.1–IT7.11 — Twin IA integration checks (Epic 7 + TCI core); includes IT7.9 evidence-threshold (Memory GET /twin/procedural)
# Traceability: QA_AND_TEST_PLAN.md §12 + §13, BACKLOG_DEMO_2_WEEKS T7V2.x + TCI.1–TCI.10

import os
import uuid
import pytest
import requests

CHAT_TIMEOUT = 120


def _set_capture(admin_twin_settings_url: str, enabled: bool, user_id: str = "default") -> dict:
    r = requests.put(
        admin_twin_settings_url,
        json={"user_id": user_id, "capture_enabled": enabled},
        timeout=10,
    )
    assert r.status_code == 200, r.text
    data = r.json()
    capture_enabled = data.get("capture_enabled", data.get("captureEnabled"))
    assert bool(capture_enabled) is enabled
    return data


def _post_twin_events(
    twin_events_url: str,
    user_id: str,
    client_event_id: str,
    idem_key: str | None = None,
    twin_api_key: str | None = None,
) -> requests.Response:
    headers = {}
    if idem_key:
        headers["Idempotency-Key"] = idem_key
    if twin_api_key:
        headers["X-Twin-Api-Key"] = twin_api_key
    return requests.post(
        twin_events_url,
        json={
            "user_id": user_id,
            "events": [
                {
                    "type": "code_save",
                    "source": "it7",
                    "payload": {"feature": "twin-v2"},
                    "client_event_id": client_event_id,
                    "ts": "2026-02-07T00:00:00Z",
                }
            ],
        },
        headers=headers,
        timeout=10,
    )


def _post_twin_events_custom(
    twin_events_url: str,
    body: dict,
    idem_key: str | None = None,
    twin_api_key: str | None = None,
) -> requests.Response:
    headers = {}
    if idem_key:
        headers["Idempotency-Key"] = idem_key
    if twin_api_key:
        headers["X-Twin-Api-Key"] = twin_api_key
    return requests.post(twin_events_url, json=body, headers=headers, timeout=10)


def test_it7_1_ingest_accepted(twin_events_url, admin_twin_settings_url):
    """IT7.1: With capture enabled, ingest returns deterministic accepted status payload."""
    user_id = "default"
    _set_capture(admin_twin_settings_url, True, user_id=user_id)
    client_event_id = f"it7-accepted-{uuid.uuid4()}"
    r = _post_twin_events(twin_events_url, user_id, client_event_id)
    assert r.status_code == 200, r.text
    body = r.json()
    assert body.get("status_code") == "accepted"
    assert isinstance(body.get("status_message"), str) and body["status_message"]
    assert body.get("received") is True


def test_it7_2_capture_disabled_ignored_and_not_persisted(
    twin_events_url, admin_twin_settings_url, admin_work_events_url
):
    """IT7.2: With capture disabled, ingest is ignored and event is not persisted."""
    user_id = "default"
    _set_capture(admin_twin_settings_url, False, user_id=user_id)
    client_event_id = f"it7-disabled-{uuid.uuid4()}"
    r = _post_twin_events(twin_events_url, user_id, client_event_id)
    assert r.status_code == 200, r.text
    body = r.json()
    assert body.get("status_code") == "ignored_capture_disabled"
    assert body.get("ignored") is True
    assert body.get("reason") == "ignored_capture_disabled"

    r_events = requests.get(admin_work_events_url, params={"user_id": user_id, "limit": 200}, timeout=10)
    assert r_events.status_code == 200, r_events.text
    events = r_events.json()
    assert isinstance(events, list)
    assert not any(str(e.get("client_event_id")) == client_event_id for e in events)

    # Restore capture for other tests.
    _set_capture(admin_twin_settings_url, True, user_id=user_id)


def test_it7_3_unauthorized_branch_when_auth_is_enabled(twin_events_url):
    """IT7.3: Optional branch. Enforce via env when stack requires X-Twin-Api-Key."""
    require_auth = os.environ.get("TWIN_REQUIRE_AUTH_TEST", "0") == "1"
    if not require_auth:
        pytest.skip("Set TWIN_REQUIRE_AUTH_TEST=1 when orchestrator enforces TWIN_INGEST_API_KEY.")

    r = _post_twin_events(
        twin_events_url=twin_events_url,
        user_id="default",
        client_event_id=f"it7-unauth-{uuid.uuid4()}",
        twin_api_key=None,  # Intentionally missing
    )
    assert r.status_code == 401, r.text
    detail = r.json().get("detail", {})
    assert detail.get("status_code") == "unauthorized"
    assert "invalid api key" in str(detail.get("status_message", "")).lower()


def test_it7_4_idempotent_ingest_same_idempotency_key(
    twin_events_url, admin_twin_settings_url
):
    """IT7.4: Same Idempotency-Key should not duplicate side effects."""
    user_id = "default"
    _set_capture(admin_twin_settings_url, True, user_id=user_id)
    idem = f"it7-idem-{uuid.uuid4()}"

    r1 = _post_twin_events(
        twin_events_url=twin_events_url,
        user_id=user_id,
        client_event_id=f"it7-idem-first-{uuid.uuid4()}",
        idem_key=idem,
    )
    assert r1.status_code == 200, r1.text
    assert r1.json().get("status_code") in ("accepted", "idempotent")

    r2 = _post_twin_events(
        twin_events_url=twin_events_url,
        user_id=user_id,
        client_event_id=f"it7-idem-second-{uuid.uuid4()}",
        idem_key=idem,
    )
    assert r2.status_code == 200, r2.text
    body2 = r2.json()
    assert body2.get("status_code") == "idempotent"
    assert body2.get("idempotent") is True


def test_it7_5_procedural_context_enabled_chat_still_works(
    chat_url, twin_events_url, admin_twin_settings_url
):
    """IT7.5: With capture enabled and events ingested, chat with same user_id succeeds."""
    user_id = "default"
    _set_capture(admin_twin_settings_url, True, user_id=user_id)
    _post_twin_events(
        twin_events_url=twin_events_url,
        user_id=user_id,
        client_event_id=f"it7-proc-{uuid.uuid4()}",
    )
    session_id = str(uuid.uuid4())
    r_chat = requests.post(
        chat_url,
        json={
            "message": "Use my observed work patterns and suggest 2 next steps.",
            "session_id": session_id,
            "user_id": user_id,
        },
        timeout=CHAT_TIMEOUT,
    )
    assert r_chat.status_code == 200, r_chat.text
    body = r_chat.json()
    assert isinstance(body.get("response"), str) and body.get("response")


def test_it7_6_graceful_chat_when_capture_disabled(
    chat_url, admin_twin_settings_url
):
    """IT7.6: With capture disabled, chat still returns response (graceful behavior)."""
    user_id = "default"
    _set_capture(admin_twin_settings_url, False, user_id=user_id)
    session_id = str(uuid.uuid4())
    r_chat = requests.post(
        chat_url,
        json={
            "message": "Give me a concise implementation checklist.",
            "session_id": session_id,
            "user_id": user_id,
        },
        timeout=CHAT_TIMEOUT,
    )
    assert r_chat.status_code == 200, r_chat.text
    body = r_chat.json()
    assert isinstance(body.get("response"), str) and body.get("response")

    # Restore capture for subsequent test sessions.
    _set_capture(admin_twin_settings_url, True, user_id=user_id)


def test_it7_7_capture_allowlist_enforcement(twin_events_url, admin_twin_settings_url, admin_work_events_url):
    """IT7.7: non-allowlisted payload keys should not be persisted."""
    user_id = "default"
    _set_capture(admin_twin_settings_url, True, user_id=user_id)
    client_event_id = f"it7-allowlist-{uuid.uuid4()}"
    r = _post_twin_events_custom(
        twin_events_url,
        body={
            "user_id": user_id,
            "events": [
                {
                    "type": "code_save",
                    "source": "it7",
                    "payload": {
                        "file": "src/App.tsx",
                        "language": "typescript",
                        "secret_dump": "should_not_persist",
                    },
                    "client_event_id": client_event_id,
                }
            ],
        },
    )
    assert r.status_code == 200, r.text
    r_events = requests.get(admin_work_events_url, params={"user_id": user_id, "limit": 200}, timeout=10)
    assert r_events.status_code == 200, r_events.text
    target = next((e for e in r_events.json() if str(e.get("client_event_id")) == client_event_id), None)
    assert target is not None
    payload = target.get("payload") or {}
    assert "file" in payload
    assert "secret_dump" not in payload


def test_it7_8_capture_off_hard_block(twin_events_url, admin_twin_settings_url, admin_work_events_url):
    """IT7.8: capture OFF blocks persistence and returns deterministic ignored status."""
    user_id = "default"
    _set_capture(admin_twin_settings_url, False, user_id=user_id)
    client_event_id = f"it7-hardblock-{uuid.uuid4()}"
    r = _post_twin_events(twin_events_url, user_id, client_event_id)
    assert r.status_code == 200, r.text
    body = r.json()
    assert body.get("status_code") == "ignored_capture_disabled"
    assert body.get("ignored") is True
    r_events = requests.get(admin_work_events_url, params={"user_id": user_id, "limit": 200}, timeout=10)
    assert r_events.status_code == 200, r_events.text
    assert not any(str(e.get("client_event_id")) == client_event_id for e in r_events.json())
    _set_capture(admin_twin_settings_url, True, user_id=user_id)


def test_it7_9_evidence_threshold_gates_procedural(
    twin_events_url, admin_twin_settings_url, memory_engine_url
):
    """
    IT7.9: Procedural rank lines appear only when count meets PROCEDURAL_EVIDENCE_THRESHOLD (2).
    Stack path: gateway ingest → memory batch → refresh; then GET /twin/procedural.
    """
    user_id = f"it7-9-thresh-{uuid.uuid4().hex[:12]}"
    event_type = f"it7_evtype_{uuid.uuid4().hex[:8]}"
    _set_capture(admin_twin_settings_url, True, user_id=user_id)

    def _ingest_one(client_event_id: str) -> None:
        r = _post_twin_events_custom(
            twin_events_url,
            body={
                "user_id": user_id,
                "events": [
                    {
                        "type": event_type,
                        "source": "it7",
                        "payload": {"gate": "it7.9"},
                        "client_event_id": client_event_id,
                        "ts": "2026-02-07T00:00:00Z",
                    }
                ],
            },
        )
        assert r.status_code == 200, r.text
        st = (r.json() or {}).get("status_code", "")
        assert st in ("accepted", "idempotent", "ok"), r.text

    def _get_summary() -> str:
        pr = requests.get(
            f"{memory_engine_url.rstrip('/')}/twin/procedural",
            params={"user_id": user_id},
            timeout=10,
        )
        assert pr.status_code == 200, pr.text
        return (pr.json() or {}).get("summary") or ""

    _ingest_one(f"it7-9-first-{uuid.uuid4()}")
    s1 = _get_summary()
    assert "Not enough repeated evidence yet to produce procedural hints." in s1
    assert event_type not in s1

    _ingest_one(f"it7-9-second-{uuid.uuid4()}")
    s2 = _get_summary()
    assert "Operational patterns from recent work signals" in s2
    assert event_type in s2
    assert "observed 2 times" in s2


def test_it7_10_procedural_block_visibility(chat_url, twin_events_url, admin_twin_settings_url):
    """
    IT7.10 (behavioral smoke): procedural path remains visible as a non-breaking chat augmentation
    when capture is enabled and events exist.
    """
    user_id = "default"
    _set_capture(admin_twin_settings_url, True, user_id=user_id)
    _post_twin_events(twin_events_url, user_id, client_event_id=f"it7-visibility-{uuid.uuid4()}")
    r_chat = requests.post(
        chat_url,
        json={
            "message": "Use observed work patterns and propose concise next steps.",
            "session_id": str(uuid.uuid4()),
            "user_id": user_id,
        },
        timeout=CHAT_TIMEOUT,
    )
    assert r_chat.status_code == 200, r_chat.text
    assert isinstance(r_chat.json().get("response"), str)


def test_it7_11_graceful_fallback_ux(chat_url, admin_twin_settings_url):
    """IT7.11: fallback path remains non-blocking for chat UX."""
    user_id = "default"
    _set_capture(admin_twin_settings_url, False, user_id=user_id)
    r_chat = requests.post(
        chat_url,
        json={
            "message": "Give me an implementation checklist with verification commands.",
            "session_id": str(uuid.uuid4()),
            "user_id": user_id,
        },
        timeout=CHAT_TIMEOUT,
    )
    assert r_chat.status_code == 200, r_chat.text
    assert isinstance(r_chat.json().get("response"), str) and r_chat.json()["response"].strip()
    _set_capture(admin_twin_settings_url, True, user_id=user_id)


if __name__ == "__main__":
    # Allow: python it7_twin_v2.py  (same as: python -m pytest it7_twin_v2.py -v)
    raise SystemExit(pytest.main([__file__, "-v"]))
