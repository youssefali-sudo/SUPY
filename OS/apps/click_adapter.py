"""Fail-closed validator for Ubuntu Touch Click application source trees.

This adapter validates package metadata only. It never builds, installs,
launches, signs, or changes device policy.
"""
from __future__ import annotations

import configparser
import json
import re
import shlex
from pathlib import Path
from typing import Any, Iterable


class ClickPackageError(ValueError):
    """Raised when a Click package source tree is invalid or unsupported."""


_CLICK_NAME = re.compile(r"^[a-z][a-z0-9]*(?:\.[a-z][a-z0-9-]*){2,}$")
_CLICK_VERSION = re.compile(r"^\d+(?:\.\d+){1,3}$")
_SHELL_META = re.compile(r"[;&|<>\n\r\x00]")
_ALLOWED_EXECUTABLES = {"qmlscene", "qml"}


def _inside_file(root: Path, relative: Any, field: str) -> Path:
    if not isinstance(relative, str) or not relative.strip():
        raise ClickPackageError(f"{field} must be a non-empty relative path")
    candidate = Path(relative)
    if candidate.is_absolute() or ".." in candidate.parts or "\\" in relative:
        raise ClickPackageError(f"{field} must stay inside the package directory")
    resolved = (root / candidate).resolve(strict=True)
    try:
        resolved.relative_to(root)
    except ValueError as exc:
        raise ClickPackageError(f"{field} resolves outside the package directory") from exc
    if not resolved.is_file():
        raise ClickPackageError(f"{field} must point to a regular file")
    if (root / candidate).is_symlink():
        raise ClickPackageError(f"{field} must not be a symlink")
    return resolved


def _read_json(path: Path, label: str) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ClickPackageError(f"{label} is not valid UTF-8 JSON: {exc}") from exc
    if not isinstance(value, dict):
        raise ClickPackageError(f"{label} must be a JSON object")
    return value


def _validate_desktop(path: Path, root: Path) -> dict[str, str]:
    parser = configparser.ConfigParser(interpolation=None, strict=True)
    parser.optionxform = str
    try:
        with path.open(encoding="utf-8") as stream:
            parser.read_file(stream)
    except (OSError, UnicodeError, configparser.Error) as exc:
        raise ClickPackageError(f"desktop entry is invalid: {exc}") from exc
    if not parser.has_section("Desktop Entry"):
        raise ClickPackageError("desktop entry must contain [Desktop Entry]")
    section = parser["Desktop Entry"]
    required = ("Name", "Exec", "Icon", "Type", "Terminal", "X-Ubuntu-Touch")
    missing = [key for key in required if not section.get(key, "").strip()]
    if missing:
        raise ClickPackageError("desktop entry missing: " + ", ".join(missing))
    if section["Type"] != "Application":
        raise ClickPackageError("desktop Type must be Application")
    if section["Terminal"].lower() != "false":
        raise ClickPackageError("desktop Terminal must be false")
    if section["X-Ubuntu-Touch"].lower() != "true":
        raise ClickPackageError("desktop X-Ubuntu-Touch must be true")
    exec_value = section["Exec"].strip()
    if _SHELL_META.search(exec_value):
        raise ClickPackageError("desktop Exec contains shell control characters")
    try:
        tokens = shlex.split(exec_value, posix=True)
    except ValueError as exc:
        raise ClickPackageError("desktop Exec has invalid quoting") from exc
    if not tokens or tokens[0] not in _ALLOWED_EXECUTABLES:
        raise ClickPackageError("desktop Exec must use an approved QML runtime command")
    if any(token.startswith("%") for token in tokens[1:]):
        raise ClickPackageError("desktop Exec field codes are not supported by this adapter")
    icon = section["Icon"].strip()
    if Path(icon).is_absolute() or ".." in Path(icon).parts or "\\" in icon:
        raise ClickPackageError("desktop Icon must be a package-relative path")
    icon_path = (root / icon).resolve(strict=True)
    try:
        icon_path.relative_to(root)
    except ValueError as exc:
        raise ClickPackageError("desktop Icon resolves outside the package directory") from exc
    if not icon_path.is_file() or (root / icon).is_symlink():
        raise ClickPackageError("desktop Icon must reference a regular package file")
    return {key: section[key].strip() for key in required}


def validate_click_source(
    package_root: str | Path,
    *,
    expected_framework: str,
    supported_policy_versions: Iterable[str | int | float],
    supported_policy_groups: Iterable[str],
) -> dict[str, Any]:
    """Validate one staged Click package against an explicit platform profile.

    The caller must supply framework and AppArmor capabilities from a pinned,
    qualified target. No defaults are inferred from a different Ubuntu Touch
    release.
    """
    root_arg = Path(package_root)
    if root_arg.is_symlink():
        raise ClickPackageError("package root must not be a symlink")
    root = root_arg.resolve(strict=True)
    if not root.is_dir():
        raise ClickPackageError("package root must be a directory")
    if not isinstance(expected_framework, str) or not expected_framework.strip():
        raise ClickPackageError("expected_framework must be explicitly configured")

    manifest = _read_json(_inside_file(root, "manifest.json", "manifest"), "Click manifest")
    required = ("name", "title", "version", "description", "framework", "maintainer", "hooks")
    missing = [key for key in required if not isinstance(manifest.get(key), str if key != "hooks" else dict) or (key != "hooks" and not str(manifest.get(key, "")).strip())]
    if missing:
        raise ClickPackageError("Click manifest missing or invalid: " + ", ".join(missing))
    if not _CLICK_NAME.fullmatch(manifest["name"]):
        raise ClickPackageError("Click package name must be a reverse-domain identifier")
    if not _CLICK_VERSION.fullmatch(manifest["version"]):
        raise ClickPackageError("Click package version must be numeric dotted version")
    if manifest["framework"] != expected_framework:
        raise ClickPackageError("Click framework does not match the pinned target framework")

    hooks = manifest["hooks"]
    if not hooks:
        raise ClickPackageError("Click manifest must declare at least one hook")
    if set(manifest) - set(required):
        raise ClickPackageError("Click manifest contains unsupported top-level fields")
    normalized_hooks: dict[str, Any] = {}
    supported_versions = {str(value) for value in supported_policy_versions}
    supported_groups = set(supported_policy_groups)
    for hook_name, hook in hooks.items():
        if not isinstance(hook_name, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", hook_name):
            raise ClickPackageError("hook names must be lowercase identifiers")
        if not isinstance(hook, dict) or set(hook) != {"apparmor", "desktop"}:
            raise ClickPackageError(f"hook {hook_name} must declare exactly apparmor and desktop")
        apparmor_path = _inside_file(root, hook["apparmor"], f"{hook_name}.apparmor")
        desktop_path = _inside_file(root, hook["desktop"], f"{hook_name}.desktop")
        policy = _read_json(apparmor_path, f"{hook_name} AppArmor policy")
        if set(policy) != {"policy_version", "policy_groups"}:
            raise ClickPackageError(f"{hook_name} AppArmor policy has unsupported fields")
        if str(policy["policy_version"]) not in supported_versions:
            raise ClickPackageError(f"{hook_name} AppArmor policy version is not supported by target")
        groups = policy["policy_groups"]
        if not isinstance(groups, list) or any(not isinstance(group, str) for group in groups):
            raise ClickPackageError(f"{hook_name} policy_groups must be a list of strings")
        if len(groups) != len(set(groups)):
            raise ClickPackageError(f"{hook_name} policy_groups must not contain duplicates")
        unknown = sorted(set(groups) - supported_groups)
        if unknown:
            raise ClickPackageError(f"{hook_name} uses unsupported AppArmor groups: " + ", ".join(unknown))
        desktop = _validate_desktop(desktop_path, root)
        normalized_hooks[hook_name] = {
            "apparmor": hook["apparmor"],
            "desktop": hook["desktop"],
            "policy_version": str(policy["policy_version"]),
            "policy_groups": sorted(groups),
            "desktop_entry": desktop,
        }

    return {
        "valid": True,
        "package_name": manifest["name"],
        "title": manifest["title"],
        "version": manifest["version"],
        "framework": manifest["framework"],
        "hooks": normalized_hooks,
        "installable": False,
        "buildable": False,
        "launchable": False,
        "reason": "metadata_validated_only",
    }
