"""
HTTP client for Learning Engine prompt rules (O2.3 — LE2.2).
"""
import httpx


class LearningClient:
    """Fetches prompt tuning rules from Learning Engine GET /rules."""

    def __init__(self, base_url: str, timeout: float = 5.0):
        self._base = (base_url or "").rstrip("/")
        self._timeout = timeout
        self._client: httpx.AsyncClient | None = None

    async def _get_client(self) -> httpx.AsyncClient:
        if self._client is None or self._client.is_closed:
            self._client = httpx.AsyncClient(timeout=self._timeout)
        return self._client

    async def get_prompt_rules(self) -> list[str]:
        """
        GET /rules from Learning Engine. Returns list of rule strings.
        On failure (unavailable, timeout), returns empty list (graceful degradation).
        """
        if not self._base:
            return []
        try:
            client = await self._get_client()
            r = await client.get(f"{self._base}/rules")
            r.raise_for_status()
            data = r.json()
            rules = data.get("rules")
            return list(rules) if isinstance(rules, list) else []
        except Exception:
            return []

    async def post_training_example(
        self,
        input_context: str,
        wrong_output: str,
        desired_output: str = "",
    ) -> bool:
        """
        POST /training-examples to Learning Engine (LE2.1).
        Called when user sends negative feedback; creates training example and error memory.
        Returns True on success, False on failure (graceful: do not fail the feedback request).
        """
        if not self._base:
            return False
        try:
            client = await self._get_client()
            r = await client.post(
                f"{self._base}/training-examples",
                json={
                    "input_context": input_context,
                    "wrong_output": wrong_output,
                    "desired_output": desired_output,
                },
            )
            r.raise_for_status()
            return True
        except Exception:
            return False

    async def aclose(self):
        if self._client and not self._client.is_closed:
            await self._client.aclose()
