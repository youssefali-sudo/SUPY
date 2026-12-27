"""Resource-boundary authorization using OS-derived D-Bus peer identity.

This is a policy adapter contract. A platform integration must provide a
resolver backed by authenticated process/package ownership and an authenticated
user session. This module never trusts app/user identity from request JSON.
"""
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Callable

from OS.apps.permission_protocol import authorize_request


def authorize_resource_access(
    store: Any,
    manifest: Mapping[str, Any],
    peer_identity: Mapping[str, Any],
    request: Mapping[str, Any],
    identity_resolver: Callable[[str, int], Mapping[str, Any]] | None,
    trust_registry: Mapping[str, Any] | None = None,
    signature_verifier: Callable[[str, str, bytes, str], bool] | None = None,
) -> dict[str, Any]:
    """Resolve app/user from bus credentials, then apply trust and permission policy."""
    denied = {"allowed": False, "reason": "peer_identity_untrusted"}
    if not isinstance(peer_identity, Mapping):
        return denied
    if peer_identity.get("authenticated_peer") is not True:
        return denied
    if peer_identity.get("identity_source") != "system_dbus_credentials":
        return denied
    sender = peer_identity.get("sender_unique_name")
    uid = peer_identity.get("unix_uid")
    if (not isinstance(sender, str) or not sender.startswith(":")
            or not isinstance(uid, int) or isinstance(uid, bool) or uid < 0):
        return denied
    if not callable(identity_resolver):
        return {"allowed": False, "reason": "identity_resolver_unavailable"}
    try:
        resolved = identity_resolver(sender, uid)
    except Exception:
        return {"allowed": False, "reason": "identity_resolution_failed"}
    if not isinstance(resolved, Mapping):
        return {"allowed": False, "reason": "identity_resolution_failed"}

    app_id = resolved.get("app_id")
    user_id = resolved.get("user_id")
    if not isinstance(app_id, str) or not app_id.strip():
        return {"allowed": False, "reason": "app_identity_unresolved"}
    if not isinstance(user_id, str) or not user_id.strip():
        return {"allowed": False, "reason": "user_identity_unresolved"}
    if not isinstance(manifest, Mapping) or manifest.get("id") != app_id:
        return {"allowed": False, "reason": "peer_app_manifest_mismatch"}
    if not isinstance(request, Mapping) or request.get("app_id") != app_id:
        return {"allowed": False, "reason": "peer_app_request_mismatch"}

    decision = authorize_request(
        store, manifest, user_id, request, trust_registry, signature_verifier
    )
    return {**decision, "peer_uid": uid, "identity_source": "system_dbus_credentials"}
