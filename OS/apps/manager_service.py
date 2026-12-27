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
    AuthenticatedInstalledSnapshot,
)


class AppManagerServiceError(ValueError):
    """Raised when App Manager inputs cannot be safely aggregated."""


def build_manager_snapshot(
    apps_root: str | Path,
    *,
    authenticated_snapshot: AuthenticatedInstalledSnapshot | None = None,
) -> dict[str, Any]:
    """Return UI-ready source and installed lists without performing actions.

    Installed data is accepted only as a bridge-issued wrapper. A caller-supplied
    boolean is never accepted as proof of platform authentication.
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
    if authenticated_snapshot is not None:
        if (not isinstance(authenticated_snapshot, AuthenticatedInstalledSnapshot)
                or not authenticated_snapshot.is_bridge_issued()):
            raise AppManagerServiceError("installed_snapshot_not_bridge_authenticated")
        installed = authenticated_snapshot.inventory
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
