"""SQLite-backed offline-first outbox. This module performs no network requests."""
from __future__ import annotations
import json
import sqlite3
import uuid
from pathlib import Path
from typing import Any

class OfflineQueue:
    MAX_PAYLOAD_BYTES = 256 * 1024

    def __init__(self, database: str | Path):
        self.database = str(database)
        self._initialize()

    def _connect(self):
        db = sqlite3.connect(self.database, timeout=10)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys = ON")
        return db

    def _initialize(self):
        with self._connect() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS outbox (
                id TEXT PRIMARY KEY, kind TEXT NOT NULL, payload_json TEXT NOT NULL,
                state TEXT NOT NULL CHECK(state IN ('pending','acknowledged')),
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                acknowledged_at TEXT)""")
            db.execute("CREATE INDEX IF NOT EXISTS idx_outbox_state_created ON outbox(state, created_at)")

    def enqueue(self, kind: str, payload: dict[str, Any], event_id: str | None = None) -> str:
        if not isinstance(kind, str) or not kind.strip() or len(kind) > 80:
            raise ValueError("kind must be a non-empty string up to 80 characters")
        if not isinstance(payload, dict):
            raise ValueError("payload must be a JSON object")
        encoded = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        if len(encoded.encode("utf-8")) > self.MAX_PAYLOAD_BYTES:
            raise ValueError("payload exceeds local queue size limit")
        identifier = event_id or str(uuid.uuid4())
        if not isinstance(identifier, str) or not identifier.strip() or len(identifier) > 128:
            raise ValueError("event_id must be a non-empty string up to 128 characters")
        with self._connect() as db:
            db.execute("INSERT OR IGNORE INTO outbox(id,kind,payload_json,state) VALUES(?,?,?,'pending')",
                       (identifier, kind.strip(), encoded))
            row = db.execute("SELECT kind,payload_json FROM outbox WHERE id=?", (identifier,)).fetchone()
            if row["kind"] != kind.strip() or row["payload_json"] != encoded:
                raise ValueError("event_id already exists with different content")
        return identifier

    def pending(self, limit: int = 50) -> list[dict[str, Any]]:
        if not isinstance(limit, int) or limit < 1 or limit > 500:
            raise ValueError("limit must be between 1 and 500")
        with self._connect() as db:
            rows = db.execute("SELECT id,kind,payload_json,created_at FROM outbox WHERE state='pending' "
                              "ORDER BY created_at,id LIMIT ?", (limit,)).fetchall()
        return [{"id": r["id"], "kind": r["kind"], "payload": json.loads(r["payload_json"]),
                 "created_at": r["created_at"]} for r in rows]

    def acknowledge(self, event_id: str) -> bool:
        with self._connect() as db:
            cursor = db.execute("UPDATE outbox SET state='acknowledged',acknowledged_at=CURRENT_TIMESTAMP "
                                "WHERE id=? AND state='pending'", (event_id,))
            return cursor.rowcount == 1

    def counts(self) -> dict[str, int]:
        with self._connect() as db:
            rows = db.execute("SELECT state,COUNT(*) AS total FROM outbox GROUP BY state").fetchall()
        result = {"pending": 0, "acknowledged": 0}
        result.update({r["state"]: r["total"] for r in rows})
        return result
