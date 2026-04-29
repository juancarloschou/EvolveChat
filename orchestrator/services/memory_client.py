"""
HTTP client for Memory Engine episodic store.
"""
import httpx


class MemoryClient:
    def __init__(self, base_url: str, timeout: float = 10.0):
        self._base = base_url.rstrip("/")
        self._timeout = timeout
        self._client: httpx.AsyncClient | None = None

    async def _get_client(self) -> httpx.AsyncClient:
        if self._client is None or self._client.is_closed:
            self._client = httpx.AsyncClient(timeout=self._timeout)
        return self._client

    async def get_last_turns(self, session_id: str, n: int = 10) -> list[dict]:
        """Get last N turns: list of { role, content, id? }."""
        client = await self._get_client()
        r = await client.get(f"{self._base}/sessions/{session_id}/turns", params={"n": n})
        if r.status_code == 404 or r.status_code == 200 and not r.json():
            return []
        r.raise_for_status()
        return r.json()

    async def append_turn(
        self,
        session_id: str,
        user_message: str,
        assistant_message: str,
        message_id: str | None = None,
        user_id: str | None = None,
    ):
        """Append one conversation turn."""
        client = await self._get_client()
        payload = {
            "user_message": user_message,
            "assistant_message": assistant_message,
        }
        if message_id:
            payload["message_id"] = message_id
        if user_id:
            payload["user_id"] = user_id
        r = await client.post(f"{self._base}/sessions/{session_id}/turns", json=payload)
        r.raise_for_status()

    async def store_feedback(self, session_id: str, message_id: str, positive: bool, user_id: str | None = None):
        """Store feedback (👍/👎)."""
        client = await self._get_client()
        r = await client.post(
            f"{self._base}/feedback",
            json={
                "session_id": session_id,
                "message_id": message_id,
                "positive": positive,
                "user_id": user_id,
            },
        )
        r.raise_for_status()

    async def get_identity(self) -> dict:
        """Get current bot identity from memory-engine GET /identity (O2.1 — M1.2)."""
        client = await self._get_client()
        r = await client.get(f"{self._base}/identity")
        r.raise_for_status()
        return r.json()

    async def post_twin_work_events_batch(
        self,
        user_id: str,
        events: list[dict],
        idempotency_key: str | None = None,
    ) -> dict:
        """POST /twin/work-events/batch (Epic 7)."""
        client = await self._get_client()
        body: dict = {"user_id": user_id, "events": events}
        if idempotency_key:
            body["idempotency_key"] = idempotency_key
        r = await client.post(f"{self._base}/twin/work-events/batch", json=body)
        r.raise_for_status()
        return r.json()

    async def get_twin_settings(self, user_id: str = "default") -> dict:
        client = await self._get_client()
        r = await client.get(f"{self._base}/twin/settings", params={"user_id": user_id})
        r.raise_for_status()
        return r.json()

    async def get_twin_procedural(self, user_id: str = "default") -> dict | None:
        client = await self._get_client()
        r = await client.get(f"{self._base}/twin/procedural", params={"user_id": user_id})
        r.raise_for_status()
        data = r.json()
        summary = (data.get("summary") or "").strip()
        stats = data.get("stats") or {}
        if not summary and not stats:
            return None
        return data

    async def aclose(self):
        if self._client and not self._client.is_closed:
            await self._client.aclose()
