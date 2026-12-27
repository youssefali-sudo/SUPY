"""Read-only application inventory for the SUPY App Manager foundation.

The catalog discovers source manifests only. It does not install, execute,
remove, update, or grant permissions to applications.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from OS.apps.registry import AppManifestError, load_manifest


class AppCatalogError(ValueError):
    """Raised when the application inventory cannot be safely constructed."""


def build_app_catalog(apps_root: str | Path) -> dict[str, Any]:
    """Validate app folders and return a deterministic source inventory.

    Invalid apps are reported as blocked entries rather than silently skipped.
    Duplicate application IDs block every conflicting entry.
    """
    root = Path(apps_root).resolve(strict=True)
    if not root.is_dir():
        raise AppCatalogError("apps_root must be a directory")

    entries: list[dict[str, Any]] = []
    ids: dict[str, list[int]] = {}
    for app_dir in sorted((p for p in root.iterdir() if p.is_dir() or p.is_symlink()), key=lambda p: p.name):
        manifest_path = app_dir / "manifest.json"
        if app_dir.is_symlink():
            entries.append({
                "source_directory": app_dir.name,
                "app_id": None,
                "name": {"en": app_dir.name, "ar": app_dir.name},
                "version": None,
                "description": None,
                "declared_permissions": [],
                "manifest_valid": False,
                "status": "blocked",
                "reason": "application_directory_symlink",
                "launchable": False,
                "installable": False,
                "permission_grants": "not_available",
            })
            continue
        if not manifest_path.exists() and not manifest_path.is_symlink():
            continue
        entry: dict[str, Any] = {
            "source_directory": app_dir.name,
            "app_id": None,
            "name": {"en": app_dir.name, "ar": app_dir.name},
            "version": None,
            "description": None,
            "declared_permissions": [],
            "manifest_valid": False,
            "status": "blocked",
            "reason": None,
            "launchable": False,
            "installable": False,
            "permission_grants": "not_available",
        }
        try:
            manifest = load_manifest(manifest_path, app_dir)
            entry.update({
                "app_id": manifest["id"],
                "name": manifest["name"],
                "version": manifest["version"],
                "description": manifest["description"],
                "declared_permissions": manifest["permissions"],
                "manifest_valid": True,
                "status": "source_available",
                "reason": "validated_source_only",
            })
            ids.setdefault(manifest["id"], []).append(len(entries))
        except (AppManifestError, OSError) as exc:
            entry["reason"] = str(exc)
        entries.append(entry)

    for app_id, indexes in ids.items():
        if len(indexes) > 1:
            for index in indexes:
                entries[index]["status"] = "blocked"
                entries[index]["reason"] = "duplicate_application_id"

    return {
        "schema_version": 1,
        "source": "filesystem_manifests",
        "entries": entries,
        "summary": {
            "total": len(entries),
            "valid": sum(bool(item["manifest_valid"]) for item in entries),
            "blocked": sum(item["status"] == "blocked" for item in entries),
            "launchable": 0,
            "installable": 0,
        },
        "capabilities": {
            "install": False,
            "launch": False,
            "uninstall": False,
            "update": False,
            "persistent_permission_grants": False,
            "runtime_permission_enforcement": False,
        },
    }
