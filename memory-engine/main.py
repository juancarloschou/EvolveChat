"""
Memory Engine — Episodic store (MongoDB), identity (PostgreSQL). Save/load conversation turns by session_id; expose current bot identity.
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings

from episodic.store import EpisodicStore
from identity.store import IdentityStore
from twin.store import TwinStore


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


class WorkEventItem(BaseModel):
    type: str
    source: str = "unknown"
    payload: dict = Field(default_factory=dict)
    ts: str | None = None
    client_event_id: str | None = None


class WorkEventsBatchRequest(BaseModel):
    user_id: str = "default"
    events: list[WorkEventItem] = Field(default_factory=list)
    idempotency_key: str | None = None


class TwinSettingsBody(BaseModel):
    user_id: str = "default"
    capture_enabled: bool = True


@asynccontextmanager
async def lifespan(app: FastAPI):
    s = Settings()
    app.state.settings = s
    app.state.store = EpisodicStore(s.mongodb_uri, s.db_name)
    await app.state.store.connect()
    app.state.twin_store = TwinStore(app.state.store.database)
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


# --- Epic 7: Personal cognitive twin (work events, settings, procedural hints) ---


@app.post("/twin/work-events/batch")
async def twin_work_events_batch(body: WorkEventsBatchRequest):
    """Ingest batched work events from orchestrator (US7.1)."""
    twin: TwinStore = app.state.twin_store
    events_payload = [e.model_dump(exclude_none=True) for e in body.events]
    result = await twin.append_work_events_batch(
        body.user_id,
        events_payload,
        body.idempotency_key,
    )
    if result.get("inserted", 0) > 0:
        await twin.refresh_procedural_hint(body.user_id)
    return result


@app.get("/admin/work-events")
async def admin_work_events(user_id: str = "default", limit: int = 100):
    """Admin: recent work events for timeline (US7.1)."""
    if limit < 1 or limit > 500:
        raise HTTPException(status_code=400, detail="limit must be 1..500")
    twin: TwinStore = app.state.twin_store
    return await twin.list_work_events(user_id, limit)


@app.get("/twin/settings")
async def twin_get_settings(user_id: str = "default"):
    twin: TwinStore = app.state.twin_store
    return await twin.get_settings(user_id)


@app.put("/twin/settings")
async def twin_put_settings(body: TwinSettingsBody):
    twin: TwinStore = app.state.twin_store
    return await twin.put_settings(body.user_id, body.capture_enabled)


@app.get("/twin/procedural")
async def twin_get_procedural(user_id: str = "default"):
    twin: TwinStore = app.state.twin_store
    hint = await twin.get_procedural_hint(user_id)
    if not hint:
        return {"user_id": user_id, "summary": "", "stats": {}, "updated_at": None}
    return hint


@app.post("/twin/procedural/refresh")
async def twin_refresh_procedural(user_id: str = "default"):
    twin: TwinStore = app.state.twin_store
    return await twin.refresh_procedural_hint(user_id)
