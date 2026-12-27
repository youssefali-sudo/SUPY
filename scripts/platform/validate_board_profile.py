#!/usr/bin/env python3
"""Validate SUPY board-profile metadata without probing or modifying hardware."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PROFILE = ROOT / "config/platform/board-profile.template.json"

CAPABILITIES = {
    "display", "touch", "audio_output", "audio_input", "wifi", "bluetooth",
    "cellular", "camera", "gnss", "sensors", "battery", "suspend_resume",
    "storage", "usb",
}
CAPABILITY_STATES = {"unknown", "unavailable", "available", "degraded"}
HARDWARE_PATHS = {"mainline_linux", "halium", "unresolved"}
FORM_FACTORS = {"phone", "tablet", "single_board_computer", "other", "unknown"}


def validate(data: object, allow_template: bool = False) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["profile root must be a JSON object"]

    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")

    status = data.get("profile_status")
    if status not in {"template", "candidate", "qualified"}:
        errors.append("profile_status must be template, candidate, or qualified")
    if status == "template" and not allow_template:
        errors.append("template profiles require --allow-template")

    board = data.get("board")
    if not isinstance(board, dict):
        errors.append("board must be an object")
        board = {}
    for key in ("id", "vendor", "model", "architecture", "form_factor"):
        if not isinstance(board.get(key), str) or not board[key].strip():
            errors.append(f"board.{key} must be a non-empty string")
    if board.get("form_factor") not in FORM_FACTORS:
        errors.append("board.form_factor is not a supported value")

    boot = data.get("boot")
    if not isinstance(boot, dict):
        errors.append("boot must be an object")
        boot = {}
    for key in ("boot_chain", "firmware_source"):
        if not isinstance(boot.get(key), str) or not boot[key].strip():
            errors.append(f"boot.{key} must be a non-empty string")

    kernel = data.get("kernel")
    if not isinstance(kernel, dict):
        errors.append("kernel must be an object")
        kernel = {}
    for key in ("family", "version", "source_url", "device_tree_source"):
        if not isinstance(kernel.get(key), str) or not kernel[key].strip():
            errors.append(f"kernel.{key} must be a non-empty string")

    hardware = data.get("hardware_path")
    if not isinstance(hardware, dict):
        errors.append("hardware_path must be an object")
        hardware = {}
    if hardware.get("type") not in HARDWARE_PATHS:
        errors.append("hardware_path.type must be mainline_linux, halium, or unresolved")
    if hardware.get("type") == "halium":
        if not isinstance(hardware.get("halium_version"), str) or not hardware["halium_version"].strip():
            errors.append("Halium profiles must declare halium_version")
        if not isinstance(hardware.get("vendor_components_required"), bool):
            errors.append("Halium profiles must declare vendor_components_required")

    capabilities = data.get("capabilities")
    if not isinstance(capabilities, dict):
        errors.append("capabilities must be an object")
        capabilities = {}
    missing = CAPABILITIES - set(capabilities)
    extra = set(capabilities) - CAPABILITIES
    if missing:
        errors.append("missing capabilities: " + ", ".join(sorted(missing)))
    if extra:
        errors.append("unknown capabilities: " + ", ".join(sorted(extra)))
    for name, state in capabilities.items():
        if state not in CAPABILITY_STATES:
            errors.append(f"capabilities.{name} has invalid state")

    evidence = data.get("evidence")
    if not isinstance(evidence, list):
        errors.append("evidence must be an array")
    elif status == "qualified" and not evidence:
        errors.append("qualified profiles require evidence entries")

    if status == "qualified":
        placeholders = {"unselected", "unknown", "unresolved"}
        for section_name, section in (("board", board), ("boot", boot), ("kernel", kernel)):
            for key, value in section.items():
                if isinstance(value, str) and value.lower() in placeholders:
                    errors.append(f"qualified profile contains placeholder {section_name}.{key}")
        if hardware.get("type") == "unresolved":
            errors.append("qualified profile cannot have unresolved hardware path")
        if any(state == "unknown" for state in capabilities.values()):
            errors.append("qualified profile cannot contain unknown capability states")

    return errors


def main() -> int:
    args = sys.argv[1:]
    allow_template = "--allow-template" in args
    args = [arg for arg in args if arg != "--allow-template"]
    if len(args) > 1:
        print("Usage: validate_board_profile.py [--allow-template] [profile.json]", file=sys.stderr)
        return 2
    path = Path(args[0]) if args else DEFAULT_PROFILE

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        print(f"ERROR: cannot read {path}: {exc}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as exc:
        print(f"ERROR: invalid JSON in {path}: {exc}", file=sys.stderr)
        return 1

    errors = validate(data, allow_template=allow_template)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(f"OK: {path} is structurally valid (profile_status={data['profile_status']}).")
    if data["profile_status"] != "qualified":
        print("NOTE: structural validity does not prove board compatibility or bootability.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
