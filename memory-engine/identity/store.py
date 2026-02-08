"""
Identity store: single row (current bot identity) in PostgreSQL.
Schema: name, mission, tone, personality_traits, evolution_version.
M1.2 — US2.3, US4.1.
"""
from __future__ import annotations

import json
from typing import Any

import asyncpg


TABLE_NAME = "identity"
# Default EvolveChat row aligned with docs/IDENTITY_VALUES_EMOTIONS.md
DEFAULT_IDENTITY = {
    "name": "EvolveChat",
    "mission": "Help humans grow without harming them",
    "tone": "wise, approachable, honest",
    "personality_traits": ["curious", "humble", "analytical"],
    "evolution_version": "v0.1",
}


class IdentityStore:
    """PostgreSQL-backed store for bot identity (one current row)."""

    def __init__(self, dsn: str):
        self._dsn = dsn
        self._pool: asyncpg.Pool | None = None

    async def connect(self) -> None:
        self._pool = await asyncpg.create_pool(self._dsn, min_size=1, max_size=5, command_timeout=10)

    async def close(self) -> None:
        if self._pool:
            await self._pool.close()
            self._pool = None

    async def _ensure_schema(self) -> None:
        if self._pool is None:
            raise RuntimeError("not connected")
        async with self._pool.acquire() as conn:
            await conn.execute(
                """
                CREATE TABLE IF NOT EXISTS identity (
                    id SERIAL PRIMARY KEY,
                    name TEXT NOT NULL,
                    mission TEXT NOT NULL,
                    tone TEXT NOT NULL,
                    personality_traits JSONB NOT NULL,
                    evolution_version TEXT NOT NULL,
                    created_at TIMESTAMPTZ DEFAULT NOW(),
                    updated_at TIMESTAMPTZ DEFAULT NOW()
                )
                """
            )
            # Seed one row if empty (EvolveChat from IDENTITY_VALUES_EMOTIONS)
            row = await conn.fetchrow("SELECT 1 FROM identity LIMIT 1")
            if row is None:
                await conn.execute(
                    """
                    INSERT INTO identity (name, mission, tone, personality_traits, evolution_version)
                    VALUES ($1, $2, $3, $4, $5)
                    """,
                    DEFAULT_IDENTITY["name"],
                    DEFAULT_IDENTITY["mission"],
                    DEFAULT_IDENTITY["tone"],
                    json.dumps(DEFAULT_IDENTITY["personality_traits"]),
                    DEFAULT_IDENTITY["evolution_version"],
                )

    async def get_identity(self) -> dict[str, Any]:
        """Return the current identity (single row; latest by evolution_version if multiple)."""
        if self._pool is None:
            raise RuntimeError("not connected")
        async with self._pool.acquire() as conn:
            await self._ensure_schema()
            row = await conn.fetchrow(
                "SELECT name, mission, tone, personality_traits, evolution_version FROM identity ORDER BY evolution_version DESC LIMIT 1"
            )
        if row is None:
            return dict(DEFAULT_IDENTITY)
        traits = row["personality_traits"]
        if isinstance(traits, str):
            traits = json.loads(traits) if traits.strip().startswith("[") else [t.strip() for t in traits.split(",")]
        elif not isinstance(traits, list):
            traits = list(traits) if traits else []
        return {
            "name": row["name"],
            "mission": row["mission"],
            "tone": row["tone"],
            "personality_traits": traits,
            "evolution_version": row["evolution_version"],
        }
