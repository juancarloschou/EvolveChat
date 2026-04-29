"""
Twin / shadow layer: work events (Mongo), capture consent settings, procedural hints.
Epic 7 — personal observation path.
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone
import re
from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from motor.motor_asyncio import AsyncIOMotorDatabase
else:
    AsyncIOMotorDatabase = Any


class TwinStore:
    """Mongo collections: work_events, twin_settings, procedural_hints, twin_idempotency."""

    COL_EVENTS = "work_events"
    COL_SETTINGS = "twin_settings"
    COL_PROCEDURAL = "procedural_hints"
    COL_IDEMPOTENCY = "twin_idempotency"
    PROCEDURAL_AGG_VERSION = "twin_proc_v1"
    REWARD_FORMULA_ID = "twin_reward_v1"
    PROCEDURAL_EVIDENCE_THRESHOLD = 2

    _ALLOWED_PAYLOAD_FIELDS = {
        "file",
        "language",
        "framework",
        "branch",
        "commit",
        "command_category",
        "outcome",
        "duration_ms",
        "retry_count",
        "project",
        "action",
        "feature",
    }
    _SECRET_PATTERNS = [
        re.compile(r"(?i)\b(api[_-]?key|token|secret|password)\b\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{8,}"),
        re.compile(r"(?i)\bghp_[A-Za-z0-9]{20,}\b"),
        re.compile(r"(?i)\bsk-[A-Za-z0-9]{16,}\b"),
    ]

    def __init__(self, db: AsyncIOMotorDatabase):
        self._db = db

    @classmethod
    def _sanitize_value(cls, value: Any) -> Any:
        if isinstance(value, str):
            for pat in cls._SECRET_PATTERNS:
                if pat.search(value):
                    return "[REDACTED_SECRET]"
            return value[:512]
        if isinstance(value, bool):
            return value
        if isinstance(value, int | float):
            return value
        return str(value)[:512]

    @classmethod
    def _sanitize_payload(cls, payload: dict[str, Any]) -> dict[str, Any]:
        clean: dict[str, Any] = {}
        for key in sorted(payload.keys()):
            if key not in cls._ALLOWED_PAYLOAD_FIELDS:
                continue
            clean[key] = cls._sanitize_value(payload[key])
        return clean

    @classmethod
    def _score_reward(cls, payload: dict[str, Any]) -> float:
        """
        TCI.7: bounded reward in [-1, +1] with explicit version id.
        Simple deterministic proxy from available event metadata.
        """
        outcome = str(payload.get("outcome") or "").strip().lower()
        retry_count = int(payload.get("retry_count") or 0) if str(payload.get("retry_count") or "").isdigit() else 0
        score = 0.0
        if outcome in {"test_pass", "build_pass", "accepted_suggestion"}:
            score += 0.6
        if outcome in {"test_fail", "build_fail", "rollback", "rejected_suggestion"}:
            score -= 0.6
        score += 0.3 if retry_count == 0 else -0.1 * min(retry_count, 3)
        return max(-1.0, min(1.0, round(score, 4)))

    @classmethod
    def _build_procedural_summary(
        cls,
        types_list: list[str],
    ) -> tuple[str, dict[str, int]]:
        if not types_list:
            return "No work signals recorded yet for this user.", {}
        counts = Counter(types_list)
        ordered_stats = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
        stats = {k: v for k, v in ordered_stats[:20]}
        top = [(k, v) for k, v in ordered_stats if v >= cls.PROCEDURAL_EVIDENCE_THRESHOLD][:8]
        lines = [f"- {t}: observed {n} times in recent activity" for t, n in top]
        if not lines:
            return "Not enough repeated evidence yet to produce procedural hints.", stats
        return (
            "Operational patterns from recent work signals (descriptive, not a quality judgment):\n"
            + "\n".join(lines),
            stats,
        )

    async def append_work_events_batch(
        self,
        user_id: str,
        events: list[dict[str, Any]],
        idempotency_key: str | None = None,
    ) -> dict[str, Any]:
        """
        Insert normalized work events. If idempotency_key was already used for this user, skip insert.
        Each event: type (str), source (str), optional payload (dict), optional ts (ISO str), optional client_event_id.
        """
        uid = (user_id or "default").strip() or "default"
        now_iso = datetime.now(timezone.utc).isoformat()

        if idempotency_key:
            col_id = self._db[self.COL_IDEMPOTENCY]
            dup = await col_id.find_one({"user_id": uid, "key": idempotency_key})
            if dup:
                return {"ok": True, "inserted": 0, "idempotent": True}

        docs: list[dict[str, Any]] = []
        for e in events:
            etype = str(e.get("type") or "unknown").strip()[:128]
            source = str(e.get("source") or "unknown").strip()[:64]
            payload_raw = e.get("payload") if isinstance(e.get("payload"), dict) else {}
            payload = self._sanitize_payload(payload_raw)
            ts = e.get("ts") if isinstance(e.get("ts"), str) else now_iso
            client_event_id = e.get("client_event_id")
            if client_event_id:
                existing = await self._db[self.COL_EVENTS].find_one({
                    "user_id": uid,
                    "client_event_id": str(client_event_id)[:256],
                })
                if existing:
                    continue
            docs.append({
                "user_id": uid,
                "type": etype,
                "source": source,
                "payload": payload,
                "reward_score": self._score_reward(payload),
                "reward_formula_id": self.REWARD_FORMULA_ID,
                "ts": ts[:64],
                "client_event_id": str(client_event_id)[:256] if client_event_id else None,
                "ingested_at": now_iso,
            })

        inserted = 0
        if docs:
            await self._db[self.COL_EVENTS].insert_many(docs)
            inserted = len(docs)

        if idempotency_key:
            await self._db[self.COL_IDEMPOTENCY].insert_one({
                "user_id": uid,
                "key": idempotency_key[:256],
                "ts": now_iso,
            })

        return {"ok": True, "inserted": inserted, "idempotent": False}

    async def list_work_events(self, user_id: str, limit: int = 100) -> list[dict[str, Any]]:
        uid = (user_id or "default").strip() or "default"
        if limit < 1 or limit > 500:
            limit = 100
        cur = (
            self._db[self.COL_EVENTS]
            .find({"user_id": uid})
            .sort("ingested_at", -1)
            .limit(limit)
        )
        out: list[dict[str, Any]] = []
        async for doc in cur:
            doc.pop("_id", None)
            out.append(doc)
        return out

    async def get_settings(self, user_id: str) -> dict[str, Any]:
        uid = (user_id or "default").strip() or "default"
        doc = await self._db[self.COL_SETTINGS].find_one({"user_id": uid})
        if not doc:
            return {"user_id": uid, "capture_enabled": True}
        return {
            "user_id": uid,
            "capture_enabled": bool(doc.get("capture_enabled", True)),
        }

    async def put_settings(self, user_id: str, capture_enabled: bool) -> dict[str, Any]:
        uid = (user_id or "default").strip() or "default"
        now_iso = datetime.now(timezone.utc).isoformat()
        await self._db[self.COL_SETTINGS].update_one(
            {"user_id": uid},
            {"$set": {"user_id": uid, "capture_enabled": capture_enabled, "updated_at": now_iso}},
            upsert=True,
        )
        return {"user_id": uid, "capture_enabled": capture_enabled}

    async def refresh_procedural_hint(self, user_id: str, window: int = 300) -> dict[str, Any]:
        """
        Aggregate recent work_events into a short procedural summary (Phase B).
        """
        uid = (user_id or "default").strip() or "default"
        if window < 10 or window > 2000:
            window = 300
        cur = (
            self._db[self.COL_EVENTS]
            .find({"user_id": uid})
            .sort("ingested_at", -1)
            .limit(window)
        )
        types_list: list[str] = []
        async for doc in cur:
            types_list.append(str(doc.get("type") or "unknown"))

        summary, stats = self._build_procedural_summary(types_list)

        now_iso = datetime.now(timezone.utc).isoformat()
        await self._db[self.COL_PROCEDURAL].update_one(
            {"user_id": uid},
            {
                "$set": {
                    "user_id": uid,
                    "summary": summary,
                    "stats": stats,
                    "updated_at": now_iso,
                    "source_event_count": len(types_list),
                    "aggregation_version": self.PROCEDURAL_AGG_VERSION,
                    "evidence_threshold": self.PROCEDURAL_EVIDENCE_THRESHOLD,
                }
            },
            upsert=True,
        )
        return {"user_id": uid, "summary": summary, "stats": stats, "updated_at": now_iso}

    async def get_procedural_hint(self, user_id: str) -> dict[str, Any] | None:
        uid = (user_id or "default").strip() or "default"
        doc = await self._db[self.COL_PROCEDURAL].find_one({"user_id": uid})
        if not doc:
            return None
        return {
            "user_id": uid,
            "summary": doc.get("summary") or "",
            "stats": doc.get("stats") or {},
            "updated_at": doc.get("updated_at"),
            "aggregation_version": doc.get("aggregation_version") or self.PROCEDURAL_AGG_VERSION,
            "evidence_threshold": int(doc.get("evidence_threshold") or self.PROCEDURAL_EVIDENCE_THRESHOLD),
        }
