"""
Memory Engine — Episodic store (MongoDB), identity (PostgreSQL). Save/load conversation turns by session_id; expose current bot identity.
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings

from episodic.store import EpisodicStore
from identity.store import IdentityStore


class Settings(BaseSettings):
    mongodb_uri: str = Field(default="mongodb://localhost:27017", alias="MONGODB_URI")
    db_name: str = Field(default="godai", alias="MONGODB_DB_NAME")
    # PostgreSQL for identity (M1.2). Use postgresql://user:pass@host:port/dbname
    identity_db_uri: str = Field(
        default="postgresql://postgres:postgres@localhost:5432/godmarketing",
        alias="IDENTITY_DB_URI",
    )

    class Config:
        env_file = ".env"
        extra = "ignore"


class AppendTurnRequest(BaseModel):
    user_message: str
    assistant_message: str
    message_id: str | None = None
    user_id: str | None = None


class TurnItem(BaseModel):
    role: str
    content: str
    id: str | None = None


class FeedbackRequest(BaseModel):
    session_id: str
    message_id: str
    positive: bool
    user_id: str | None = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    s = Settings()
    app.state.settings = s
    app.state.store = EpisodicStore(s.mongodb_uri, s.db_name)
    await app.state.store.connect()
    app.state.identity_store = IdentityStore(s.identity_db_uri)
    await app.state.identity_store.connect()
    yield
    await app.state.identity_store.close()
    await app.state.store.close()


app = FastAPI(title="EvolveChat Memory Engine", version="0.1.0", lifespan=lifespan)


@app.get("/health")
async def health():
    try:
        await app.state.store.ping()
        return {"status": "healthy"}
    except Exception as e:
        return {"status": "unhealthy", "detail": str(e)}


@app.get("/sessions/{session_id}/turns", response_model=list[TurnItem])
async def get_turns(session_id: str, n: int = 10):
    """Get last N turns for session (for prompt context)."""
    if n < 1 or n > 100:
        raise HTTPException(status_code=400, detail="n must be between 1 and 100")
    store: EpisodicStore = app.state.store
    turns = await store.get_last_turns(session_id, n)
    return [TurnItem(role=t["role"], content=t["content"], id=t.get("id")) for t in turns]


@app.post("/sessions/{session_id}/turns")
async def append_turn(session_id: str, body: AppendTurnRequest):
    """Append one conversation turn (user + assistant messages)."""
    store: EpisodicStore = app.state.store
    await store.append_turn(
        session_id=session_id,
        user_message=body.user_message,
        assistant_message=body.assistant_message,
        message_id=body.message_id,
        user_id=body.user_id,
    )
    return {"ok": True}


@app.get("/admin/stats")
async def admin_stats():
    """Usage and feedback stats for admin dashboard (US1.3)."""
    store: EpisodicStore = app.state.store
    return await store.get_stats()


@app.get("/admin/sessions", response_model=list[dict])
async def admin_sessions(limit: int = 50):
    """List recent sessions for admin (US5.1)."""
    if limit < 1 or limit > 200:
        raise HTTPException(status_code=400, detail="limit must be 1..200")
    store: EpisodicStore = app.state.store
    return await store.list_sessions(limit=limit)


@app.get("/admin/errors", response_model=list[dict])
async def admin_errors(limit: int = 100):
    """List negative feedback for admin (US5.2 / G2.3)."""
    if limit < 1 or limit > 500:
        raise HTTPException(status_code=400, detail="limit must be 1..500")
    store: EpisodicStore = app.state.store
    return await store.list_negative_feedback(limit=limit)


@app.post("/feedback")
async def feedback(body: FeedbackRequest):
    """Store user feedback (👍/👎) for a message (US3.1)."""
    store: EpisodicStore = app.state.store
    await store.store_feedback(
        session_id=body.session_id,
        message_id=body.message_id,
        positive=body.positive,
        user_id=body.user_id,
    )
    return {"received": True}


# --- Identity (M1.2 — US2.3, US4.1) ---

class IdentityResponse(BaseModel):
    name: str
    mission: str
    tone: str
    personality_traits: list[str]
    evolution_version: str


@app.get("/identity", response_model=IdentityResponse)
async def get_identity():
    """Return current bot identity for orchestrator / UI (M1.2)."""
    identity_store: IdentityStore = app.state.identity_store
    try:
        data = await identity_store.get_identity()
        return IdentityResponse(**data)
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Identity store unavailable: {e!s}") from e
