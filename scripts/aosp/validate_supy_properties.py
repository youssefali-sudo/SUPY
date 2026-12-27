#!/usr/bin/env python3
"""Validate the SUPY-owned Android product property fragment."""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path

DEFAULT_PATH = Path("device/supy/common/supy_system_properties.mk")
PROPERTY_RE = re.compile(r"^([a-zA-Z0-9_.-]+)=([a-zA-Z0-9_.-]+)$")
ALLOWED_KEYS = {
    "ro.supy.brand", "ro.supy.product", "ro.supy.device_family",
    "ro.supy.release_track", "ro.supy.ui.variant",
}

def parse_properties(path: Path) -> list[tuple[str, str]]:
    text = path.read_text(encoding="utf-8")
    logical_lines = []
    pending = ""
    for raw_line in text.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line:
            continue
        if line.endswith("\\"):
            pending += " " + line[:-1].strip()
            continue
        logical_lines.append((pending + " " + line).strip())
        pending = ""
    if pending:
        raise ValueError("file ends with an unfinished line continuation")
    entries = []
    for line in logical_lines:
        if not line.startswith("PRODUCT_SYSTEM_PROPERTIES +="):
            raise ValueError(f"unexpected make directive: {line}")
        payload = line.split("+=", 1)[1].strip()
        for item in payload.split():
            match = PROPERTY_RE.fullmatch(item)
            if not match:
                raise ValueError(f"invalid property assignment: {item}")
            entries.append((match.group(1), match.group(2)))
    return entries

def validate(path: Path) -> list[str]:
    errors = []
    try:
        entries = parse_properties(path)
    except (OSError, UnicodeError, ValueError) as exc:
        return [str(exc)]
    if not entries:
        errors.append("no Android system properties were found")
    seen = set()
    for key, value in entries:
        if key in seen:
            errors.append(f"duplicate property: {key}")
        seen.add(key)
        if not key.startswith("ro.supy."):
            errors.append(f"property is outside the SUPY namespace: {key}")
        if key not in ALLOWED_KEYS:
            errors.append(f"property is not in the reviewed allowlist: {key}")
        if not value:
            errors.append(f"empty value for property: {key}")
        if any(word in value.lower() for word in ("password", "secret", "token", "private_key")):
            errors.append(f"potential secret-like value for property: {key}")
    for key in sorted(ALLOWED_KEYS - seen):
        errors.append(f"required property is missing: {key}")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path, default=DEFAULT_PATH)
    args = parser.parse_args()
    errors = validate(args.path)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"SUPY Android property fragment is valid: {args.path}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
