"""SQLite-backed, fail-closed per-user app permission decisions.

This is a policy/store component, not a trusted consent UI or OS enforcement.
The platform must authenticate the user and enforce decisions at resource
service boundaries before production use.
"""
from __future__ import annotations

import re
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Mapping

from OS.apps.permissions import evaluate_permission

_USER_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._@:-]{0,127}$")


class PermissionStoreError(ValueError):
    """Raised when a permission decision cannot be safely stored."""


class PermissionStore:
    def __init__(self, database_path: str | Path):
        self.database_path = Path(database_path)
        if str(self.database_path) == ":memory:":
            raise PermissionStoreError("use a file-backed database for persistent decisions")
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        if self.database_path.exists() and self.database_path.is_symlink():
            raise PermissionStoreError("permission database must not be a symlink")
        self._initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(str(self.database_path), timeout=5.0)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    @contextmanager
    def _connection(self):
        db = self._connect()
        try:
            with db:
                yield db
        finally:
            db.close()

    def _initialize(self) -> None:
        with self._connection() as db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS permission_decisions (
                    user_id TEXT NOT NULL,
                    app_id TEXT NOT NULL,
                    permission TEXT NOT NULL,
                    decision TEXT NOT NULL CHECK (decision IN ('granted', 'denied', 'revoked')),
                    updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
                    PRIMARY KEY (user_id, app_id, permission)
                )
            """)
            db.execute("""
                CREATE TABLE IF NOT EXISTS permission_audit (
                    sequence INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id TEXT NOT NULL,
                    app_id TEXT NOT NULL,
                    permission TEXT NOT NULL,
                    decision TEXT NOT NULL CHECK (decision IN ('granted', 'denied', 'revoked')),
                    recorded_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
                )
            """)
            db.execute("""
                CREATE TABLE IF NOT EXISTS protocol_requests (
                    request_id TEXT PRIMARY KEY,
                    user_id TEXT NOT NULL,
                    app_id TEXT NOT NULL,
                    permission TEXT NOT NULL,
                    allowed INTEGER NOT NULL CHECK (allowed IN (0, 1)),
                    reason TEXT NOT NULL,
                    recorded_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
                )
            """)

    @staticmethod
    def _validate_request(manifest: Mapping[str, Any], permission: str, user_id: str) -> str:
        if not isinstance(manifest, Mapping):
            raise PermissionStoreError("manifest must be an object")
        app_id = manifest.get("id")
        if not isinstance(app_id, str) or not app_id.strip():
            raise PermissionStoreError("invalid app identity")
        if not isinstance(user_id, str) or not _USER_ID.fullmatch(user_id):
            raise PermissionStoreError("invalid user scope")
        # A grant can only be recorded for a permission declared by this app.
        check = evaluate_permission(manifest, permission, set())
        if check["reason"] not in ("user_grant_required",):
            raise PermissionStoreError("permission is unknown, invalid, or not declared")
        return app_id

    def record_consent(self, manifest: Mapping[str, Any], permission: str,
                       user_id: str, decision: str) -> dict[str, str]:
        app_id = self._validate_request(manifest, permission, user_id)
        if decision not in ("allow", "deny"):
            raise PermissionStoreError("consent decision must be allow or deny")
        stored = "granted" if decision == "allow" else "denied"
        with self._connection() as db:
            db.execute("""
                INSERT INTO permission_decisions(user_id, app_id, permission, decision)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(user_id, app_id, permission) DO UPDATE SET
                    decision=excluded.decision,
                    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
            """, (user_id, app_id, permission, stored))
            db.execute("""
                INSERT INTO permission_audit(user_id, app_id, permission, decision)
                VALUES (?, ?, ?, ?)
            """, (user_id, app_id, permission, stored))
        return {"app_id": app_id, "permission": permission, "decision": stored}

    def revoke(self, manifest: Mapping[str, Any], permission: str,
               user_id: str) -> dict[str, str]:
        app_id = self._validate_request(manifest, permission, user_id)
        with self._connection() as db:
            db.execute("""
                INSERT INTO permission_decisions(user_id, app_id, permission, decision)
                VALUES (?, ?, ?, 'revoked')
                ON CONFLICT(user_id, app_id, permission) DO UPDATE SET
                    decision='revoked',
                    updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
            """, (user_id, app_id, permission))
            db.execute("""
                INSERT INTO permission_audit(user_id, app_id, permission, decision)
                VALUES (?, ?, ?, 'revoked')
            """, (user_id, app_id, permission))
        return {"app_id": app_id, "permission": permission, "decision": "revoked"}

    def granted_permissions(self, app_id: str, user_id: str) -> set[str]:
        if not isinstance(app_id, str) or not app_id.strip():
            raise PermissionStoreError("invalid app identity")
        if not isinstance(user_id, str) or not _USER_ID.fullmatch(user_id):
            raise PermissionStoreError("invalid user scope")
        with self._connection() as db:
            rows = db.execute("""
                SELECT permission FROM permission_decisions
                WHERE app_id=? AND user_id=? AND decision='granted'
            """, (app_id, user_id)).fetchall()
        return {row["permission"] for row in rows}

    def check(self, manifest: Mapping[str, Any], permission: str,
              user_id: str) -> dict[str, str | bool]:
        if not isinstance(manifest, Mapping):
            return {"allowed": False, "reason": "invalid_manifest"}
        app_id = manifest.get("id")
        try:
            grants = self.granted_permissions(app_id, user_id)
        except PermissionStoreError:
            return {"allowed": False, "reason": "invalid_scope"}
        return evaluate_permission(manifest, permission, grants)

    def audit_history(self, user_id: str, app_id: str) -> list[dict[str, str]]:
        if not isinstance(user_id, str) or not _USER_ID.fullmatch(user_id):
            raise PermissionStoreError("invalid user scope")
        if not isinstance(app_id, str) or not app_id.strip():
            raise PermissionStoreError("invalid app identity")
        with self._connection() as db:
            rows = db.execute("""
                SELECT permission, decision, recorded_at FROM permission_audit
                WHERE user_id=? AND app_id=? ORDER BY sequence
            """, (user_id, app_id)).fetchall()
        return [dict(row) for row in rows]

    def record_protocol_request(self, request_id: str, user_id: str, app_id: str,
                                permission: str, allowed: bool, reason: str) -> bool:
        """Persist a protocol request ID once; return False on replay or storage error."""
        if not isinstance(request_id, str) or len(request_id) != 36:
            return False
        if not isinstance(user_id, str) or not _USER_ID.fullmatch(user_id):
            return False
        if not isinstance(app_id, str) or not app_id.strip():
            return False
        if not isinstance(permission, str) or not permission.strip():
            return False
        if not isinstance(allowed, bool) or not isinstance(reason, str):
            return False
        try:
            with self._connection() as db:
                db.execute("""INSERT INTO protocol_requests
                    (request_id, user_id, app_id, permission, allowed, reason)
                    VALUES (?, ?, ?, ?, ?, ?)""",
                    (request_id, user_id, app_id, permission, int(allowed), reason))
            return True
        except sqlite3.IntegrityError:
            return False
        except sqlite3.Error:
            return False
