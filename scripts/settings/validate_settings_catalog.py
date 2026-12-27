#!/usr/bin/env python3
"""Validate the SUPY Settings v1 navigation catalog."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

DEFAULT_PATH = Path("config/settings/settings-catalog.v1.json")
CATEGORY_KEYS = {"id", "title", "titleEn", "icon", "offline", "items"}
ITEM_KEYS = {"id", "title", "owner", "operation", "sensitivity", "capability", "offline"}
OWNERS = {"ubuntu_touch_platform", "supy_settings", "supy_platform"}
SENSITIVITY = {"normal", "protected", "critical"}
OPERATIONS = {
    "delegate_platform_settings",
    "read_only_platform_status",
    "platform_supported_preference",
    "planned_signed_ota_flow",
}
OFFLINE = {
    "fully_available", "show_cached_state", "show_local_state",
    "show_unavailable_state", "show_last_verified_state", "show_offline_message",
}


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return [f"cannot read valid JSON: {exc}"]

    if data.get("schemaVersion") != "1.0.0":
        errors.append("schemaVersion must be 1.0.0")
    if data.get("status") != "proposed":
        errors.append("catalog status must remain proposed until implementation is verified")
    categories = data.get("categories")
    if not isinstance(categories, list) or not categories:
        return errors + ["categories must be a non-empty array"]

    category_ids: set[str] = set()
    item_ids: set[str] = set()
    for category in categories:
        if not isinstance(category, dict):
            errors.append("each category must be an object")
            continue
        missing = CATEGORY_KEYS - category.keys()
        if missing:
            errors.append(f"category missing keys: {', '.join(sorted(missing))}")
        cid = category.get("id")
        if not isinstance(cid, str) or not cid:
            errors.append("category id must be a non-empty string")
        elif cid in category_ids:
            errors.append(f"duplicate category id: {cid}")
        else:
            category_ids.add(cid)
        if category.get("offline") not in OFFLINE:
            errors.append(f"category {cid}: invalid offline policy")
        items = category.get("items")
        if not isinstance(items, list) or not items:
            errors.append(f"category {cid}: items must be a non-empty array")
            continue
        for item in items:
            if not isinstance(item, dict):
                errors.append(f"category {cid}: each item must be an object")
                continue
            missing = ITEM_KEYS - item.keys()
            if missing:
                errors.append(f"item in {cid} missing keys: {', '.join(sorted(missing))}")
                continue
            iid = item["id"]
            if not isinstance(iid, str) or not iid:
                errors.append(f"category {cid}: item id must be a non-empty string")
            elif iid in item_ids:
                errors.append(f"duplicate setting id: {iid}")
            else:
                item_ids.add(iid)
            if item["owner"] not in OWNERS:
                errors.append(f"{iid}: invalid owner")
            if item["operation"] not in OPERATIONS:
                errors.append(f"{iid}: invalid operation")
            if item["sensitivity"] not in SENSITIVITY:
                errors.append(f"{iid}: invalid sensitivity")
            if item["offline"] not in OFFLINE:
                errors.append(f"{iid}: invalid offline policy")
            if item["sensitivity"] == "critical" and item["owner"] == "supy_settings":
                errors.append(f"{iid}: critical setting cannot be owned by presentation-only SUPY Settings")
            if item["sensitivity"] == "critical" and item["operation"] == "platform_supported_preference":
                errors.append(f"{iid}: critical setting cannot use a normal preference operation")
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
    print(f"SUPY Settings catalog is valid: {args.path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
