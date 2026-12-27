"""Tamper-evident SHA-256 audit chain; not a signature or a secure anchor."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
from typing import Any

GENESIS = "0" * 64

def _canonical(record: dict[str, Any]) -> bytes:
    return json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")

def append_event(path: str | Path, event: dict[str, Any]) -> str:
    if not isinstance(event, dict) or not event:
        raise ValueError("event must be a non-empty object")
    if "hash" in event or "previous_hash" in event:
        raise ValueError("reserved audit fields cannot be supplied")
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    previous = GENESIS
    if target.exists() and target.stat().st_size:
        result = verify_log(target)
        if not result["valid"]:
            raise ValueError("refusing to append to an invalid audit chain")
        previous = result["head"]
    body = {"previous_hash": previous, "event": event}
    digest = hashlib.sha256(_canonical(body)).hexdigest()
    with target.open("ab") as stream:
        stream.write(_canonical({**body, "hash": digest}) + b"\\n")
        stream.flush()
    return digest

def verify_log(path: str | Path) -> dict[str, Any]:
    target = Path(path)
    if not target.exists():
        return {"valid": True, "events": 0, "head": GENESIS}
    previous, count = GENESIS, 0
    try:
        with target.open("rb") as stream:
            for number, line in enumerate(stream, start=1):
                row = json.loads(line.decode("utf-8"))
                if not isinstance(row, dict) or set(row) != {"previous_hash", "event", "hash"}:
                    return {"valid": False, "events": count, "head": previous, "line": number}
                if row["previous_hash"] != previous:
                    return {"valid": False, "events": count, "head": previous, "line": number}
                body = {"previous_hash": row["previous_hash"], "event": row["event"]}
                expected = hashlib.sha256(_canonical(body)).hexdigest()
                if not isinstance(row["hash"], str) or row["hash"] != expected:
                    return {"valid": False, "events": count, "head": previous, "line": number}
                previous, count = expected, count + 1
    except (OSError, UnicodeError, json.JSONDecodeError, TypeError):
        return {"valid": False, "events": count, "head": previous, "line": count + 1}
    return {"valid": True, "events": count, "head": previous}
