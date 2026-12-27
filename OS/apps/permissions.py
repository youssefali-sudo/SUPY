"""Fail-closed app permission decision policy.

This module decides whether a declared app permission has an explicit grant.
It does not install apps, persist grants, create sandbox profiles, or enforce
operating-system access controls.
"""
from __future__ import annotations

from collections.abc import Mapping, Set
from typing import Any

_ALLOWED_PERMISSIONS = {
    "storage.local",
    "network.client",
    "camera.capture",
    "microphone.record",
    "location.coarse",
    "notifications.display",
    "telephony.call",
    "telephony.sms",
}


def evaluate_permission(
    manifest: Mapping[str, Any],
    permission: str,
    granted_permissions: Set[str] | set[str] | frozenset[str],
) -> dict[str, str | bool]:
    """Return an allow/deny decision for one app-permission pair.

    A permission is allowed only when it is known, declared by this manifest,
    and explicitly present in the caller-supplied grant set.
    """
    if not isinstance(manifest, Mapping):
        return {"allowed": False, "reason": "invalid_manifest"}
    app_id = manifest.get("id")
    if not isinstance(app_id, str) or not app_id.strip():
        return {"allowed": False, "reason": "invalid_app_identity"}
    if not isinstance(permission, str) or permission not in _ALLOWED_PERMISSIONS:
        return {"allowed": False, "reason": "unknown_permission"}
    declared = manifest.get("permissions", [])
    if not isinstance(declared, list) or any(not isinstance(item, str) for item in declared):
        return {"allowed": False, "reason": "invalid_permission_declarations"}
    if permission not in declared:
        return {"allowed": False, "reason": "not_declared"}
    if not isinstance(granted_permissions, (set, frozenset)):
        return {"allowed": False, "reason": "invalid_grant_set"}
    if permission not in granted_permissions:
        return {"allowed": False, "reason": "user_grant_required"}
    return {"allowed": True, "reason": "explicit_grant", "app_id": app_id,
            "permission": permission}
