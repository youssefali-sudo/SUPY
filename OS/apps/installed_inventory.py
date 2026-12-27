"""Validate an externally supplied Click installed-package snapshot.

This module never invokes Click, D-Bus, pkcon, or any system command. A future
trusted platform bridge may supply a snapshot collected from the target OS.
"""
from __future__ import annotations

import json
import re
from typing import Any


class InstalledInventoryError(ValueError):
    """Raised when an installed-package snapshot is unsafe or malformed."""


_PACKAGE_ID = re.compile(r"^[a-z0-9][a-z0-9.+-]*(?:\.[a-z0-9][a-z0-9+-]*)+$")
_VERSION = re.compile(r"^[0-9]+(?:\.[0-9A-Za-z+-]+)*$")


def validate_installed_snapshot(snapshot: Any) -> dict[str, Any]:
    """Validate a Click manifest-list snapshot and return a normalized inventory.

    Expected input is an object with schema_version=1, source='click-list',
    scope='current-user' or 'all-users', and a packages array. Each package
    needs a reverse-domain name and a numeric dotted version. Optional title
    is display-only. The caller is responsible for obtaining the snapshot
    from a trusted platform service; this function does not establish trust.
    """
    if not isinstance(snapshot, dict):
        raise InstalledInventoryError("snapshot_must_be_object")
    if snapshot.get("schema_version") != 1:
        raise InstalledInventoryError("unsupported_snapshot_schema")
    if snapshot.get("source") != "click-list":
        raise InstalledInventoryError("unsupported_snapshot_source")
    scope = snapshot.get("scope")
    if scope not in {"current-user", "all-users"}:
        raise InstalledInventoryError("invalid_snapshot_scope")
    packages = snapshot.get("packages")
    if not isinstance(packages, list):
        raise InstalledInventoryError("packages_must_be_array")

    normalized: list[dict[str, str]] = []
    seen: set[str] = set()
    for index, item in enumerate(packages):
        if not isinstance(item, dict):
            raise InstalledInventoryError(f"package_{index}_must_be_object")
        name = item.get("name")
        version = item.get("version")
        title = item.get("title", name)
        if not isinstance(name, str) or not _PACKAGE_ID.fullmatch(name):
            raise InstalledInventoryError(f"package_{index}_invalid_name")
        if not isinstance(version, str) or not _VERSION.fullmatch(version):
            raise InstalledInventoryError(f"package_{index}_invalid_version")
        if not isinstance(title, str) or not title.strip() or len(title) > 120:
            raise InstalledInventoryError(f"package_{index}_invalid_title")
        if name in seen:
            raise InstalledInventoryError("duplicate_installed_package_id")
        seen.add(name)
        normalized.append({"name": name, "version": version, "title": title.strip()})

    normalized.sort(key=lambda package: package["name"])
    return {
        "schema_version": 1,
        "source": "external_click_snapshot",
        "scope": scope,
        "entries": normalized,
        "summary": {"total": len(normalized)},
        "capabilities": {
            "install": False,
            "launch": False,
            "uninstall": False,
            "update": False,
            "snapshot_trusted": False,
            "runtime_permission_enforcement": False,
        },
    }


_AUTHENTICATED_SNAPSHOT_ISSUER = object()


class AuthenticatedInstalledSnapshot:
    """Immutable-by-interface wrapper created only after a trusted verifier approves."""
    __slots__ = ("_inventory_json", "_issuer")

    def __init__(self, issuer: object, inventory: dict[str, Any]):
        if issuer is not _AUTHENTICATED_SNAPSHOT_ISSUER:
            raise PermissionError("authenticated snapshots are bridge-issued only")
        self._inventory_json = json.dumps(
            inventory, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
            allow_nan=False,
        )
        self._issuer = issuer

    @property
    def inventory(self) -> dict[str, Any]:
        """Return a defensive copy; consumers cannot mutate verified state."""
        return json.loads(self._inventory_json)

    def is_bridge_issued(self) -> bool:
        return self._issuer is _AUTHENTICATED_SNAPSHOT_ISSUER


def authenticate_installed_snapshot(snapshot: Any, *, verifier: Any) -> AuthenticatedInstalledSnapshot:
    """Validate a detached JSON snapshot and require a platform-owned origin verifier."""
    if not callable(verifier):
        raise InstalledInventoryError("snapshot_verifier_unavailable")
    try:
        snapshot_json = json.dumps(
            snapshot, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
            allow_nan=False,
        )
        detached_snapshot = json.loads(snapshot_json)
    except (TypeError, ValueError, RecursionError) as exc:
        raise InstalledInventoryError("snapshot_not_canonical_json") from exc

    inventory = validate_installed_snapshot(detached_snapshot)
    try:
        approved = verifier(json.loads(snapshot_json))
    except Exception as exc:
        raise InstalledInventoryError("snapshot_verification_failed") from exc
    if approved is not True:
        raise InstalledInventoryError("snapshot_origin_untrusted")
    return AuthenticatedInstalledSnapshot(_AUTHENTICATED_SNAPSHOT_ISSUER, inventory)
