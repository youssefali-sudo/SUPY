"""SUPY local permission broker request protocol v1.

The caller identity and user identity must come from an authenticated platform
adapter, never from an untrusted request payload. Trust verification and grant
checking are policy decisions only; this module does not enforce device I/O.
"""
from __future__ import annotations
import uuid
from collections.abc import Mapping
from typing import Any, Callable

from .trust_registry import evaluate_trust

PROTOCOL_VERSION = "SUPY-PERM/1"
_BINDINGS = {
    "storage.local": {("storage", "read"), ("storage", "write")},
    "network.client": {("network", "connect")},
    "camera.capture": {("camera", "capture")},
    "microphone.record": {("microphone", "record")},
    "location.coarse": {("location", "read")},
    "notifications.display": {("notifications", "post")},
    "telephony.call": {("telephony", "call")},
    "telephony.sms": {("telephony", "send_sms")},
}


def authorize_request(store: Any, manifest: Mapping[str, Any], user_id: str,
                      request: Mapping[str, Any],
                      trust_registry: Mapping[str, Any] | None = None,
                      signature_verifier: Callable[[str, str, bytes, str], bool] | None = None
                      ) -> dict[str, str | bool]:
    """Require verified publisher provenance before consulting user grants."""
    denied = {"allowed": False, "reason": "invalid_request"}
    if not isinstance(request, Mapping) or not isinstance(manifest, Mapping):
        return denied
    required = {"protocol", "request_id", "app_id", "permission", "resource", "operation"}
    if set(request.keys()) != required:
        return denied
    if request.get("protocol") != PROTOCOL_VERSION:
        return {"allowed": False, "reason": "unsupported_protocol"}
    try:
        request_id = str(uuid.UUID(request["request_id"]))
    except (ValueError, TypeError, AttributeError):
        return denied
    if request_id != request.get("request_id"):
        return denied
    app_id = manifest.get("id")
    if not isinstance(app_id, str) or request.get("app_id") != app_id:
        return {"allowed": False, "reason": "app_identity_mismatch"}

    # No grant can override an absent or invalid publisher trust decision.
    trust = evaluate_trust(manifest, trust_registry or {}, signature_verifier)
    if trust.get("trusted") is not True:
        return {"allowed": False, "reason": "app_not_trusted",
                "trust_reason": str(trust.get("reason", "untrusted"))}

    permission, resource, operation = (request.get("permission"),
                                       request.get("resource"), request.get("operation"))
    if not all(isinstance(v, str) and v for v in (permission, resource, operation)):
        return denied
    if (resource, operation) not in _BINDINGS.get(permission, set()):
        return {"allowed": False, "reason": "permission_operation_mismatch"}
    try:
        decision = store.check(manifest, permission, user_id)
        allowed = bool(decision.get("allowed", False))
        reason = str(decision.get("reason", "policy_denied"))
        recorded = store.record_protocol_request(request_id, user_id, app_id,
                                                 permission, allowed, reason)
    except Exception:
        return {"allowed": False, "reason": "policy_service_unavailable"}
    if not recorded:
        return {"allowed": False, "reason": "replay_detected"}
    return {"allowed": allowed, "reason": reason, "request_id": request_id,
            "app_id": app_id, "permission": permission,
            "trust_state": "verified"}
