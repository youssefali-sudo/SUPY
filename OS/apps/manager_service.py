"""Read-only aggregation layer for the SUPY App Manager.

This module adapts validated source manifests and (optionally) an externally
authenticated installed-package snapshot into the UI's stable data contract.
It never discovers packages, invokes system commands, or performs app actions.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from OS.apps.catalog import build_app_catalog
from OS.apps.reconciliation import reconcile_app_inventories
from OS.apps.installed_inventory import (
    InstalledInventoryError,
    validate_installed_snapshot,
)


class AppManagerServiceError(ValueError):
    """Raised when App Manager inputs cannot be safely aggregated."""


def build_manager_snapshot(
    apps_root: str | Path,
    *,
    installed_snapshot: Any = None,
    bridge_authenticated: bool = False,
) -> dict[str, Any]:
    """Return UI-ready source and installed lists without performing actions.

    The installed snapshot is ignored unless the caller explicitly attests that
    its bridge authenticated the origin. Authentication itself is outside this
    module and must be implemented by the platform integration.
    """
    source = build_app_catalog(apps_root)
    source_apps = []
    for entry in source["entries"]:
        names = entry["name"]
        title = (names.get("ar") or names.get("en")) if isinstance(names, dict) else str(names)
        source_apps.append({
            "app_id": entry["app_id"] or entry["source_directory"],
            "name": names,
            "title": title,
            "version": entry["version"],
            "description": entry["description"],
            "declared_permissions": list(entry["declared_permissions"]),
            "status": entry["status"],
            "reason": entry["reason"],
            "manifest_valid": entry["manifest_valid"],
            "launchable": False,
            "installable": False,
            "inventory_type": "source",
        })

    installed_apps: list[dict[str, Any]] = []
    bridge_available = False
    if bridge_authenticated and installed_snapshot is not None:
        try:
            installed = validate_installed_snapshot(installed_snapshot)
        except InstalledInventoryError as exc:
            raise AppManagerServiceError(str(exc)) from exc
        installed_apps = [{
            "name": item["name"],
            "app_id": item["name"],
            "display_name": item["title"],
            "title": item["title"],
            "version": item["version"],
            "inventory_type": "installed",
            "launchable": False,
            "installable": False,
        } for item in installed["entries"]]
        bridge_available = True

    reconciliation = (
        reconcile_app_inventories(source_apps, installed_apps)
        if bridge_available else None
    )

    return {
        "schema_version": 1,
        "source_apps": source_apps,
        "reconciliation": reconciliation,
        "installed_apps": installed_apps,
        "inventory_bridge_available": bridge_available,
        "summary": {
            "source_total": len(source_apps),
            "installed_total": len(installed_apps),
            "source_blocked": source["summary"]["blocked"],
        },
        "capabilities": {
            "install": False,
            "launch": False,
            "uninstall": False,
            "update": False,
            "permission_grant": False,
            "runtime_permission_enforcement": False,
        },
    }
