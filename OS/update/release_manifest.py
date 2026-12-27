"""Fail-closed release metadata and artifact-integrity validation.

This validates release metadata, compatibility, version ordering, size and
SHA-256 digest. It does NOT authenticate a publisher: a trusted signature
verification layer and protected key distribution are still required.
"""
from __future__ import annotations

import hashlib
import re
from datetime import date
from typing import Any, Mapping

_VERSION = re.compile(r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$")
_BOARD_ID = re.compile(r"^[a-z0-9][a-z0-9._-]{1,63}$")
_SHA256 = re.compile(r"^[a-f0-9]{64}$")
_CHANNELS = {"stable", "beta", "development"}
_REQUIRED = {
    "schema_version", "release_id", "version", "channel", "minimum_os_version",
    "security_patch_date", "board_ids", "artifact",
}


class ReleaseManifestError(ValueError):
    """Raised when release metadata or its artifact fails validation."""


def _version(value: Any, field: str) -> tuple[int, int, int]:
    if not isinstance(value, str) or not _VERSION.fullmatch(value):
        raise ReleaseManifestError(f"{field} must use numeric major.minor.patch format")
    return tuple(int(part) for part in value.split("."))


def validate_release_manifest(
    data: Mapping[str, Any],
    *,
    installed_version: str,
    board_id: str,
    artifact: bytes,
) -> dict[str, Any]:
    """Validate a candidate upgrade against the installed version and board."""
    if not isinstance(data, Mapping):
        raise ReleaseManifestError("release manifest must be an object")
    missing = _REQUIRED - set(data)
    if missing:
        raise ReleaseManifestError("missing fields: " + ", ".join(sorted(missing)))
    unknown = set(data) - _REQUIRED
    if unknown:
        raise ReleaseManifestError("unknown fields: " + ", ".join(sorted(unknown)))
    if isinstance(data["schema_version"], bool) or data["schema_version"] != 1:
        raise ReleaseManifestError("schema_version must be 1")
    release_id = data["release_id"]
    if not isinstance(release_id, str) or not release_id.strip() or len(release_id) > 96:
        raise ReleaseManifestError("release_id must be a non-empty string up to 96 characters")

    installed = _version(installed_version, "installed_version")
    candidate = _version(data["version"], "version")
    minimum = _version(data["minimum_os_version"], "minimum_os_version")
    if candidate <= installed:
        raise ReleaseManifestError("release version must be newer than installed version")
    if installed < minimum:
        raise ReleaseManifestError("installed version does not meet minimum_os_version")

    if not isinstance(data["channel"], str) or data["channel"] not in _CHANNELS:
        raise ReleaseManifestError("unsupported release channel")
    try:
        patch_date = date.fromisoformat(data["security_patch_date"])
    except (TypeError, ValueError):
        raise ReleaseManifestError("security_patch_date must be an ISO date") from None
    if patch_date.isoformat() != data["security_patch_date"]:
        raise ReleaseManifestError("security_patch_date must be canonical YYYY-MM-DD")

    boards = data["board_ids"]
    if (not isinstance(boards, list) or not boards or
            any(not isinstance(item, str) or not _BOARD_ID.fullmatch(item) for item in boards) or
            len(set(boards)) != len(boards)):
        raise ReleaseManifestError("board_ids must be a non-empty unique list of valid board IDs")
    if board_id not in boards:
        raise ReleaseManifestError("release is not compatible with this board")

    descriptor = data["artifact"]
    if not isinstance(descriptor, dict) or set(descriptor) != {"size_bytes", "sha256"}:
        raise ReleaseManifestError("artifact must contain only size_bytes and sha256")
    size = descriptor["size_bytes"]
    digest = descriptor["sha256"]
    if not isinstance(size, int) or isinstance(size, bool) or size < 1:
        raise ReleaseManifestError("artifact size_bytes must be a positive integer")
    if not isinstance(digest, str) or not _SHA256.fullmatch(digest):
        raise ReleaseManifestError("artifact sha256 must be 64 lowercase hexadecimal characters")
    if not isinstance(artifact, bytes):
        raise ReleaseManifestError("artifact must be supplied as bytes")
    if len(artifact) != size:
        raise ReleaseManifestError("artifact size does not match release metadata")
    actual = hashlib.sha256(artifact).hexdigest()
    if actual != digest:
        raise ReleaseManifestError("artifact SHA-256 does not match release metadata")

    return {
        "schema_version": 1,
        "release_id": release_id,
        "version": data["version"],
        "channel": data["channel"],
        "minimum_os_version": data["minimum_os_version"],
        "security_patch_date": patch_date.isoformat(),
        "board_ids": list(boards),
        "artifact": {"size_bytes": size, "sha256": digest},
        "publisher_authenticated": False,
        "installation_permitted": False,
    }
