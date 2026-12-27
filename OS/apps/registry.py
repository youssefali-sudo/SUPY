"""Strict, read-only validation for SUPY system-app manifests.

This module does not install, execute, sandbox, or grant permissions to apps.
It only validates metadata and confirms that a declared entrypoint stays inside
its application directory.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


class AppManifestError(ValueError):
    """Raised when an application manifest is invalid or unsafe."""


_APP_ID = re.compile(r"^[a-z][a-z0-9]*(?:\.[a-z][a-z0-9-]*){2,}$")
_ALLOWED_PERMISSIONS = {
    "storage.local",
    "network.client",
    "camera.capture",
    "microphone.record",
    "location.coarse",
    "notifications.display",\n    "telephony.call",\n    "telephony.sms",
}


def validate_manifest(data: Any) -> dict[str, Any]:
    """Validate manifest fields and return a normalized shallow copy."""
    if not isinstance(data, dict):
        raise AppManifestError("manifest must be a JSON object")
    if data.get("manifest_version") != 1:
        raise AppManifestError("manifest_version must be 1")

    app_id = data.get("id")
    if not isinstance(app_id, str) or not _APP_ID.fullmatch(app_id):
        raise AppManifestError("id must be a reverse-domain application identifier")

    name = data.get("name")
    if not isinstance(name, dict) or not all(
        isinstance(name.get(locale), str) and name[locale].strip()
        for locale in ("en", "ar")
    ):
        raise AppManifestError("name must contain non-empty en and ar strings")

    entrypoint = data.get("entrypoint")
    if not isinstance(entrypoint, str) or not entrypoint.strip():
        raise AppManifestError("entrypoint must be a non-empty relative path")
    candidate = Path(entrypoint)
    if candidate.is_absolute() or ".." in candidate.parts or "\\" in entrypoint:
        raise AppManifestError("entrypoint must not escape the application directory")

    permissions = data.get("permissions", [])
    if not isinstance(permissions, list) or any(not isinstance(p, str) for p in permissions):
        raise AppManifestError("permissions must be a list of strings")
    if len(set(permissions)) != len(permissions):
        raise AppManifestError("permissions must not contain duplicates")
    unknown = sorted(set(permissions) - _ALLOWED_PERMISSIONS)
    if unknown:
        raise AppManifestError("unsupported permissions: " + ", ".join(unknown))

    for field in ("version", "description"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise AppManifestError(f"{field} must be a non-empty string")

    return {
        "manifest_version": 1,
        "id": app_id,
        "name": {"en": name["en"].strip(), "ar": name["ar"].strip()},
        "version": data["version"].strip(),
        "description": data["description"].strip(),
        "entrypoint": candidate.as_posix(),
        "permissions": sorted(permissions),
    }


def load_manifest(manifest_path: str | Path, app_root: str | Path) -> dict[str, Any]:
    """Load and validate a manifest; reject entrypoints outside app_root."""
    root = Path(app_root).resolve(strict=True)
    path = Path(manifest_path).resolve(strict=True)
    try:
        path.relative_to(root)
    except ValueError as exc:
        raise AppManifestError("manifest file is outside the application directory") from exc

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise AppManifestError(f"cannot read valid UTF-8 JSON manifest: {exc}") from exc

    manifest = validate_manifest(data)
    entry = (root / manifest["entrypoint"]).resolve(strict=False)
    try:
        entry.relative_to(root)
    except ValueError as exc:
        raise AppManifestError("resolved entrypoint escapes the application directory") from exc
    if not entry.is_file():
        raise AppManifestError("declared entrypoint does not exist as a file")
    return manifest
