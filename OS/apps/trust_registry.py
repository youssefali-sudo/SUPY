"""SUPY Trust Registry v1: verify app provenance through a trusted verifier.

This module deliberately does not implement or pretend to implement signature
verification. Production callers must inject a platform-owned verifier backed
by a protected publisher-key store. Missing, failing, or untrusted verifiers
always produce an untrusted result.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Callable, Mapping
from typing import Any

_HEX_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_REQUIRED_ENTRY_FIELDS = {"app_id", "publisher_id", "key_id", "manifest_sha256", "signature"}


def canonical_json(value: Mapping[str, Any]) -> bytes:
    """Return deterministic UTF-8 JSON bytes for hashing and signature input."""
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False).encode("utf-8")


def manifest_digest(manifest: Mapping[str, Any]) -> str:
    if not isinstance(manifest, Mapping):
        raise ValueError("manifest must be an object")
    return hashlib.sha256(canonical_json(dict(manifest))).hexdigest()


def signature_payload(app_id: str, publisher_id: str, key_id: str,
                      digest: str) -> bytes:
    return canonical_json({
        "protocol": "SUPY-TRUST/1",
        "app_id": app_id,
        "publisher_id": publisher_id,
        "key_id": key_id,
        "manifest_sha256": digest,
    })


def evaluate_trust(manifest: Mapping[str, Any], registry: Mapping[str, Any],
                   verifier: Callable[[str, str, bytes, str], bool] | None
                   ) -> dict[str, str | bool]:
    """Verify a registry entry; verifier arguments are publisher, key, payload, signature."""
    if not isinstance(manifest, Mapping) or not isinstance(registry, Mapping):
        return {"trusted": False, "state": "untrusted", "reason": "invalid_input"}
    app_id = manifest.get("id")
    if not isinstance(app_id, str) or not app_id.strip():
        return {"trusted": False, "state": "untrusted", "reason": "invalid_app_identity"}
    entry = registry.get(app_id)
    if not isinstance(entry, Mapping) or set(entry.keys()) != _REQUIRED_ENTRY_FIELDS:
        return {"trusted": False, "state": "untrusted", "reason": "registry_entry_missing_or_invalid"}
    if entry.get("app_id") != app_id:
        return {"trusted": False, "state": "untrusted", "reason": "app_identity_mismatch"}
    publisher_id, key_id = entry.get("publisher_id"), entry.get("key_id")
    digest, signature = entry.get("manifest_sha256"), entry.get("signature")
    if not all(isinstance(v, str) and v.strip() for v in
               (publisher_id, key_id, digest, signature)):
        return {"trusted": False, "state": "untrusted", "reason": "invalid_registry_metadata"}
    if not _HEX_SHA256.fullmatch(digest):
        return {"trusted": False, "state": "untrusted", "reason": "invalid_manifest_digest"}
    try:
        actual = manifest_digest(manifest)
    except (TypeError, ValueError, UnicodeError):
        return {"trusted": False, "state": "untrusted", "reason": "manifest_not_canonicalizable"}
    if actual != digest:
        return {"trusted": False, "state": "untrusted", "reason": "manifest_digest_mismatch"}
    if not callable(verifier):
        return {"trusted": False, "state": "untrusted", "reason": "trusted_verifier_unavailable"}
    payload = signature_payload(app_id, publisher_id, key_id, digest)
    try:
        verified = verifier(publisher_id, key_id, payload, signature)
    except Exception:
        verified = False
    if verified is not True:
        return {"trusted": False, "state": "untrusted", "reason": "signature_verification_failed"}
    return {"trusted": True, "state": "verified", "reason": "signature_verified",
            "app_id": app_id, "publisher_id": publisher_id, "key_id": key_id,
            "manifest_sha256": digest}
