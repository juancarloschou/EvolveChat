"""
Episodic store: conversation turns per session_id in MongoDB.
Schema: one document per session with messages array; append-only for PMV.
"""
from datetime import datetime, timezone

from motor.motor_asyncio import AsyncIOMotorClient


class EpisodicStore:
    COLLECTION = "conversations"

    def __init__(self, uri: str, db_name: str):
        self._uri = uri
        self._db_name = db_name
        self._client: AsyncIOMotorClient | None = None
        self._db = None

    async def connect(self):
        self._client = AsyncIOMotorClient(self._uri)
        self._db = self._client[self._db_name]

    @property
    def database(self):
        """Mongo database handle (for TwinStore and other collections)."""
        return self._db

    async def close(self):
        if self._client:
            self._client.close()

    async def ping(self):
        if self._client is None:
            raise RuntimeError("not connected")
        await self._client.admin.command("ping")

    async def get_last_turns(self, session_id: str, n: int) -> list[dict]:
        """Return last n turns as [{ role, content, id? }]. Each turn = user + assistant pair."""
        col = self._db[self.COLLECTION]
        doc = await col.find_one(
            {"session_id": session_id},
            projection={"messages": {"$slice": -n * 2}},
        )
        if not doc or not doc.get("messages"):
            return []
        messages = doc["messages"]
        # We store [user, assistant, user, assistant, ...]; return last n*2 items (n pairs)
        return messages[-(n * 2) :] if len(messages) > n * 2 else messages

    async def append_turn(
        self,
        session_id: str,
        user_message: str,
        assistant_message: str,
        message_id: str | None = None,
        user_id: str | None = None,
    ):
        """Append one turn (user message + assistant message) to the session."""
        col = self._db[self.COLLECTION]
        now = datetime.now(timezone.utc).isoformat()
        user_msg = {"role": "user", "content": user_message, "ts": now}
        asst_msg = {"role": "assistant", "content": assistant_message, "ts": now}
        if message_id:
            asst_msg["id"] = message_id
        new_messages = [user_msg, asst_msg]
        await col.update_one(
            {"session_id": session_id},
            {
                "$set": {
                    "session_id": session_id,
                    "updated_at": now,
                    **({"user_id": user_id} if user_id else {}),
                },
                "$push": {"messages": {"$each": new_messages}},
            },
            upsert=True,
        )

    async def get_stats(self) -> dict:
        """Return total_conversations, total_messages, feedback_positive, feedback_negative."""
        col = self._db[self.COLLECTION]
        total_conversations = await col.count_documents({})
        pipeline = [
            {"$project": {"count": {"$size": {"$ifNull": ["$messages", []]}}}},
            {"$group": {"_id": None, "total": {"$sum": "$count"}}},
        ]
        cur = col.aggregate(pipeline)
        total_messages = 0
        async for doc in cur:
            total_messages = doc.get("total", 0)
            break
        # Feedback counts from feedback collection (US3.1)
        fb_col = self._db["feedback"]
        feedback_positive = await fb_col.count_documents({"positive": True})
        feedback_negative = await fb_col.count_documents({"positive": False})
        return {
            "total_conversations": total_conversations,
            "total_messages": total_messages,
            "feedback_positive": feedback_positive,
            "feedback_negative": feedback_negative,
        }

    async def list_sessions(self, limit: int = 50) -> list[dict]:
        """List recent sessions for admin: session_id, updated_at, message_count."""
        col = self._db[self.COLLECTION]
        pipeline = [
            {"$sort": {"updated_at": -1}},
            {"$limit": limit},
            {"$project": {
                "session_id": 1,
                "updated_at": 1,
                "user_id": 1,
                "message_count": {"$size": {"$ifNull": ["$messages", []]}},
            }},
        ]
        sessions = []
        async for doc in col.aggregate(pipeline):
            sessions.append({
                "session_id": doc["session_id"],
                "updated_at": doc.get("updated_at"),
                "user_id": doc.get("user_id"),
                "message_count": doc.get("message_count", 0),
            })
        return sessions

    async def store_feedback(self, session_id: str, message_id: str, positive: bool, user_id: str | None = None):
        """Store one feedback record (US3.1)."""
        col = self._db["feedback"]
        await col.insert_one({
            "session_id": session_id,
            "message_id": message_id,
            "positive": positive,
            "user_id": user_id,
            "ts": datetime.now(timezone.utc).isoformat(),
        })

    async def list_negative_feedback(self, limit: int = 100) -> list[dict]:
        """List negative feedback entries for admin (US5.2 / G2.3). Returns session_id, message_id, positive, ts."""
        col = self._db["feedback"]
        cursor = col.find({"positive": False}).sort("ts", -1).limit(min(limit, 500))
        items = []
        async for doc in cursor:
            items.append({
                "session_id": doc.get("session_id", ""),
                "message_id": doc.get("message_id", ""),
                "positive": doc.get("positive", False),
                "ts": doc.get("ts"),
            })
        return items
