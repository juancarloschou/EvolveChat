# Integration tests — shared fixtures (IT1.x, IT2.x)
# Traceability: QA_AND_TEST_PLAN.md, BACKLOG_DEMO_2_WEEKS.md

import os
import pytest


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


@pytest.fixture(scope="session")
def learning_engine_url():
    """Learning Engine base URL (for IT2.2). When stack runs in Docker, use host port 5002."""
    return os.environ.get("LEARNING_ENGINE_URL", "http://localhost:5002")
