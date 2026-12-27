#!/usr/bin/env python3
"""Validate the shared SUPY Original product identity make fragment.

This checks only the SUPY-owned shared fragment. It does not prove that the
fragment is included by an AOSP product, nor that an AOSP image can build.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

DEFAULT_PATH = Path("device/supy/products/supy_product_common.mk")
ASSIGNMENTS = {
    "PRODUCT_BRAND": "SUPY",
    "PRODUCT_MANUFACTURER": "SUPY",
    "PRODUCT_MODEL": "SUPY OS",
}
EXPECTED_INHERIT = "$(call inherit-product, device/supy/common/supy_system_properties.mk)"
FORBIDDEN_PREFIXES = (
    "PRODUCT_NAME", "PRODUCT_DEVICE", "PRODUCT_MODEL_ID",
    "TARGET_", "BOARD_", "PRODUCT_KERNEL", "PRODUCT_VENDOR",
)


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as exc:
        return [str(exc)]

    directives: list[str] = []
    for raw in lines:
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        directives.append(line)

    found: dict[str, str] = {}
    inherit_count = 0
    for line in directives:
        if line == EXPECTED_INHERIT:
            inherit_count += 1
            continue
        match = re.fullmatch(r"([A-Z0-9_]+)\\s*:=\\s*(.+)", line)
        if not match:
            errors.append(f"unexpected make directive: {line}")
            continue
        key, value = match.groups()
        if key in found:
            errors.append(f"duplicate assignment: {key}")
        found[key] = value.strip()
        if key.startswith(FORBIDDEN_PREFIXES):
            errors.append(f"target-specific setting is not allowed in shared fragment: {key}")

    for key, expected in ASSIGNMENTS.items():
        if found.get(key) != expected:
            errors.append(f"{key} must be exactly {expected!r}")
    for key in sorted(set(found) - set(ASSIGNMENTS)):
        errors.append(f"unreviewed assignment: {key}")
    if inherit_count != 1:
        errors.append("shared system-properties fragment must be inherited exactly once")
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
    print(f"SUPY shared product identity fragment is valid: {args.path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
