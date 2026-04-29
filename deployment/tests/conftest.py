# Integration tests — shared fixtures (IT1.x, IT2.x, IT7)
# Traceability: QA_AND_TEST_PLAN.md, BACKLOG_DEMO_2_WEEKS.md

import os
import time
import warnings

import pytest
import requests


def _it7_gateway_can_reach_memory(gateway: str) -> tuple[bool, str]:
    """
    True if GET twin-settings succeeds (Memory reachable through Gateway).
    After `docker compose up`, memory-engine may need several seconds; we retry.
    """
    url = f"{gateway.rstrip('/')}/v1/admin/twin-settings?user_id=default"
    attempts = max(1, int(os.environ.get("IT7_STACK_GATE_ATTEMPTS", "15")))
    delay = max(0.5, float(os.environ.get("IT7_STACK_GATE_DELAY_SEC", "2")))
    last_note = "no response"
    for attempt in range(attempts):
        try:
            r = requests.get(url, timeout=15)
        except requests.RequestException as exc:
            last_note = f"request error: {exc!s}"
            time.sleep(delay)
            continue
        body = (r.text or "").lower()
        last_note = f"HTTP {r.status_code}"
        if r.status_code == 200:
            return True, last_note
        if r.status_code == 502 and "memory" in body:
            last_note = f"HTTP 502 Memory unavailable (attempt {attempt + 1}/{attempts})"
            time.sleep(delay)
            continue
        # Other status: do not skip whole module (let tests fail visibly).
        return True, last_note
    return False, last_note


def pytest_collection_modifyitems(config, items):
    """
    If IT7 is collected and Memory stays unreachable via Gateway after retries, skip IT7
    with one reason instead of nine identical failures.

    - **Why everything SKIPPED:** probe still sees 502 on GET /v1/admin/twin-settings
      (Gateway up, Memory not). `/health` on the Gateway does not touch Memory.
    - **IT7_SKIP_STACK_GATE=0** — disable probe; tests run and fail per assertion.
    - See **IT7_STACK_GATE_ATTEMPTS** / **IT7_STACK_GATE_DELAY_SEC** — wait longer after Docker start.
    - Run **pytest -rs** to print skip reasons in the report.
    """
    if os.environ.get("IT7_SKIP_STACK_GATE", "1") != "1":
        return
    it7 = [i for i in items if "it7_twin_v2" in i.nodeid]
    if not it7:
        return
    gateway = os.environ.get("GATEWAY_URL", "http://localhost:8080").rstrip("/")
    ok, probe_summary = _it7_gateway_can_reach_memory(gateway)
    if ok:
        return
    reason = (
        "IT7 stack gate: GET /v1/admin/twin-settings never succeeded after retries "
        f"(last: {probe_summary}). Usually 502 + Memory unavailable from Gateway, or connection errors "
        "while compose is starting. Check memory-engine (curl http://127.0.0.1:5001/health) and "
        f"Gateway→Memory URL (compose: MemoryEngine__BaseUrl). IT7_SKIP_STACK_GATE=0 disables this gate. "
        "IT7_STACK_GATE_ATTEMPTS / IT7_STACK_GATE_DELAY_SEC tune wait. pytest -rs prints this reason."
    )
    warnings.warn(reason, UserWarning, stacklevel=1)
    skip = pytest.mark.skip(reason=reason)
    for item in it7:
        item.add_marker(skip)


@pytest.fixture(scope="session")
def gateway_url():
    return os.environ.get("GATEWAY_URL", "http://localhost:8080")


@pytest.fixture
def chat_url(gateway_url):
    return f"{gateway_url.rstrip('/')}/v1/chat"


@pytest.fixture
def health_url(gateway_url):
    return f"{gateway_url.rstrip('/')}/health"


@pytest.fixture
def feedback_url(gateway_url):
    return f"{gateway_url.rstrip('/')}/v1/feedback"


@pytest.fixture
def memory_history_url(gateway_url):
    return f"{gateway_url.rstrip('/')}/v1/memory/history"


@pytest.fixture
def admin_stats_url(gateway_url):
    return f"{gateway_url.rstrip('/')}/v1/admin/stats"


@pytest.fixture
def admin_errors_url(gateway_url):
    return f"{gateway_url.rstrip('/')}/v1/admin/errors"


@pytest.fixture
def twin_events_url(gateway_url):
    return f"{gateway_url.rstrip('/')}/v1/twin/events"


@pytest.fixture
def admin_work_events_url(gateway_url):
    return f"{gateway_url.rstrip('/')}/v1/admin/work-events"


@pytest.fixture
def admin_twin_settings_url(gateway_url):
    return f"{gateway_url.rstrip('/')}/v1/admin/twin-settings"


@pytest.fixture(scope="session")
def learning_engine_url():
    """Learning Engine base URL (for IT2.2). When stack runs in Docker, use host port 5002."""
    return os.environ.get("LEARNING_ENGINE_URL", "http://localhost:5002")


@pytest.fixture(scope="session")
def memory_engine_url():
    """Memory Engine base URL. IT7.9 reads procedural summary directly. Default: host port 5001."""
    return os.environ.get("MEMORY_ENGINE_URL", "http://localhost:5001")
