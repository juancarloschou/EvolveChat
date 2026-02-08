"""
LLM Runtime — Inference endpoint (Ollama proxy for PMV).
Exposes POST /generate: accepts prompt, returns generated text.
"""
import os
from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configuration from environment."""
    ollama_base_url: str = Field(default="http://localhost:11434", alias="OLLAMA_BASE_URL")
    default_model: str = Field(default="llama3.2", alias="OLLAMA_MODEL")
    request_timeout_seconds: float = Field(default=120.0, alias="LLM_REQUEST_TIMEOUT")

    class Config:
        env_file = ".env"
        extra = "ignore"


class GenerateRequest(BaseModel):
    """Request body for /generate."""
    prompt: str
    model: str | None = None
    max_tokens: int | None = None
    temperature: float | None = None


class GenerateResponse(BaseModel):
    """Response from /generate."""
    text: str
    model: str


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup/shutdown."""
    app.state.settings = Settings()
    yield
    # no cleanup required for httpx per-request clients


app = FastAPI(title="EvolveChat LLM Runtime", version="0.1.0", lifespan=lifespan)


@app.get("/health")
async def health():
    """Health check for load balancer/CI."""
    settings: Settings = app.state.settings
    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            r = await client.get(f"{settings.ollama_base_url.rstrip('/')}/api/tags")
            if r.status_code != 200:
                return {"status": "degraded", "ollama": "error"}
            return {"status": "healthy", "ollama": "ok"}
    except Exception as e:
        return {"status": "unhealthy", "ollama": str(e)}


@app.post("/generate", response_model=GenerateResponse)
async def generate(body: GenerateRequest):
    """
    Generate text from a prompt. Proxies to Ollama /api/generate.
    """
    settings: Settings = app.state.settings
    model = body.model or settings.default_model
    url = f"{settings.ollama_base_url.rstrip('/')}/api/generate"
    payload = {
        "model": model,
        "prompt": body.prompt,
        "stream": False,
    }
    if body.max_tokens is not None:
        payload["options"] = {"num_predict": body.max_tokens}
    if body.temperature is not None:
        payload.setdefault("options", {})["temperature"] = body.temperature

    try:
        async with httpx.AsyncClient(timeout=settings.request_timeout_seconds) as client:
            r = await client.post(url, json=payload)
            r.raise_for_status()
            data = r.json()
    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="LLM request timed out")
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=502, detail=f"Ollama error: {e.response.text}")
    except Exception as e:
        raise HTTPException(status_code=502, detail=str(e))

    text = data.get("response") or ""
    return GenerateResponse(text=text, model=data.get("model", model))
