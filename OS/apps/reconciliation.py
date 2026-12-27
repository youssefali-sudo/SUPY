"""Read-only reconciliation of source manifests and installed package metadata."""
from __future__ import annotations

from typing import Any


class ReconciliationError(ValueError):
    """Raised when inventory inputs are malformed."""


def reconcile_app_inventories(
    source_apps: Any,
    installed_apps: Any,
) -> dict[str, Any]:
    """Compare two normalized inventories without suggesting or performing actions.

    Only manifest-valid source entries participate in identity matching.
    Blocked source entries remain visible as blocked and cannot mask an installed
    package with the same identifier.
    """
    if not isinstance(source_apps, list) or not isinstance(installed_apps, list):
        raise ReconciliationError("inventories_must_be_arrays")

    source_by_id: dict[str, dict[str, Any]] = {}
    installed_by_id: dict[str, dict[str, Any]] = {}
    blocked: list[dict[str, Any]] = []

    for item in source_apps:
        if not isinstance(item, dict):
            raise ReconciliationError("source_entry_must_be_object")
        app_id = item.get("app_id")
        if not isinstance(app_id, str) or not app_id.strip():
            raise ReconciliationError("source_entry_invalid_id")
        if item.get("manifest_valid") is not True:
            blocked.append({
                "app_id": app_id,
                "source_version": item.get("version"),
                "installed_version": None,
                "status": "source_blocked",
            })
            continue
        if app_id in source_by_id:
            raise ReconciliationError("duplicate_valid_source_id")
        source_by_id[app_id] = item

    for item in installed_apps:
        if not isinstance(item, dict):
            raise ReconciliationError("installed_entry_must_be_object")
        app_id = item.get("app_id", item.get("name"))
        version = item.get("version")
        if not isinstance(app_id, str) or not app_id.strip():
            raise ReconciliationError("installed_entry_invalid_id")
        if not isinstance(version, str) or not version.strip():
            raise ReconciliationError("installed_entry_invalid_version")
        if app_id in installed_by_id:
            raise ReconciliationError("duplicate_installed_id")
        installed_by_id[app_id] = item

    results = list(blocked)
    for app_id in sorted(set(source_by_id) | set(installed_by_id)):
        source = source_by_id.get(app_id)
        installed = installed_by_id.get(app_id)
        if source and installed:
            source_version = source.get("version")
            installed_version = installed.get("version")
            status = (
                "version_mismatch"
                if source_version != installed_version
                else "source_and_installed_match"
            )
        elif source:
            source_version = source.get("version")
            installed_version = None
            status = "source_not_installed"
        else:
            source_version = None
            installed_version = installed.get("version")
            status = "installed_without_source"
        results.append({
            "app_id": app_id,
            "source_version": source_version,
            "installed_version": installed_version,
            "status": status,
        })

    counts = {
        "source_and_installed_match": 0,
        "version_mismatch": 0,
        "source_not_installed": 0,
        "installed_without_source": 0,
        "source_blocked": 0,
    }
    for item in results:
        counts[item["status"]] += 1

    return {
        "schema_version": 1,
        "entries": results,
        "summary": {"total": len(results), **counts},
        "capabilities": {
            "install": False,
            "update": False,
            "uninstall": False,
            "launch": False,
            "repair": False,
        },
    }
