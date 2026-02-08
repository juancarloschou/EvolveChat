"""
HTTP client for LLM Runtime /generate endpoint.
"""
import httpx


class LLMClient:
    def __init__(self, base_url: str, timeout: float = 120.0):
        self._base = base_url.rstrip("/")
        self._timeout = timeout
        self._client: httpx.AsyncClient | None = None

    async def _get_client(self) -> httpx.AsyncClient:
        if self._client is None or self._client.is_closed:
            self._client = httpx.AsyncClient(timeout=self._timeout)
        return self._client

    async def generate(self, prompt: str, model: str | None = None, max_tokens: int | None = None) -> str:
        """Call LLM Runtime POST /generate; return generated text."""
        client = await self._get_client()
        payload = {"prompt": prompt}
        if model:
            payload["model"] = model
        if max_tokens is not None:
            payload["max_tokens"] = max_tokens
        r = await client.post(f"{self._base}/generate", json=payload)
        r.raise_for_status()
        data = r.json()
        return data.get("text") or ""

    async def aclose(self):
        if self._client and not self._client.is_closed:
            await self._client.aclose()
