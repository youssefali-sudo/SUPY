"""Resource-boundary authorization using OS-derived D-Bus peer identity.

This is a policy adapter contract. A platform integration must provide a
resolver backed by authenticated process/package ownership and an authenticated
user session. This module never trusts app/user identity from request JSON.
"""
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Callable

from OS.apps.permission_protocol import authorize_request

_TICKET_ISSUER = object()


class AuthorizationTicket:
    """In-process capability issued only after a successful resource guard check.

    This object is not a cross-process credential and must never be serialized.
    Its constructor is intentionally gated by a module-private issuer token.
    """
    __slots__ = ("resource", "operation", "app_id", "user_id", "request_id",
                 "peer_uid", "_issuer")

    def __init__(self, issuer: object, *, resource: str, operation: str,
                 app_id: str, user_id: str, request_id: str, peer_uid: int):
        if issuer is not _TICKET_ISSUER:
            raise PermissionError("authorization tickets are guard-issued only")
        self.resource = resource
        self.operation = operation
        self.app_id = app_id
        self.user_id = user_id
        self.request_id = request_id
        self.peer_uid = peer_uid
        self._issuer = issuer

    def is_guard_issued(self) -> bool:
        return self._issuer is _TICKET_ISSUER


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
    return {**decision, "peer_uid": uid, "identity_source": "system_dbus_credentials",\n            "resolved_app_id": app_id, "resolved_user_id": user_id}


def authorize_resource_ticket(
    store: Any,
    manifest: Mapping[str, Any],
    peer_identity: Mapping[str, Any],
    request: Mapping[str, Any],
    identity_resolver: Callable[[str, int], Mapping[str, Any]] | None,
    trust_registry: Mapping[str, Any] | None = None,
    signature_verifier: Callable[[str, str, bytes, str], bool] | None = None,
) -> tuple[dict[str, Any], AuthorizationTicket | None]:
    """Return a non-serializable in-process ticket only for an allowed request."""
    decision = authorize_resource_access(
        store, manifest, peer_identity, request, identity_resolver,
        trust_registry, signature_verifier,
    )
    if decision.get("allowed") is not True:
        return decision, None
    resolved = identity_resolver(peer_identity["sender_unique_name"], peer_identity["unix_uid"])
    ticket = AuthorizationTicket(
        _TICKET_ISSUER,
        resource=request["resource"],
        operation=request["operation"],
        app_id=resolved["app_id"],
        user_id=resolved["user_id"],
        request_id=decision["request_id"],
        peer_uid=peer_identity["unix_uid"],
    )
    return decision, ticket
