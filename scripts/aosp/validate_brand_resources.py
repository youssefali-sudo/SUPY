#!/usr/bin/env python3
"""Validate SUPY Android branding resources against the versioned brand tokens.

This validates source XML consistency only. It does not compile Android
resources or prove that an AOSP product consumes them.
"""
from __future__ import annotations

import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

DEFAULT_RESOURCE_ROOT = Path("platform/android-resources/supy-branding/src/main/res")
DEFAULT_TOKENS = Path("config/ui/branding-tokens.v1.json")

COLOR_MAP = {
    "supy_icon_background": ("palette", "navyDeep"),
    "supy_navy": ("palette", "navy"),
    "supy_navy_deep": ("palette", "navyDeep"),
    "supy_blue": ("palette", "blue"),
    "supy_blue_bright": ("palette", "blueBright"),
    "supy_blue_soft": ("palette", "blueSoft"),
    "supy_silver": ("palette", "silver"),
    "supy_white": ("palette", "white"),
}
REQUIRED_STRINGS = {
    "supy_brand_name": "SUPY OS",
    "supy_brand_tagline": "A calmer way to connect",
}


def _read_resources(path: Path, tag: str) -> tuple[dict[str, str], list[str]]:
    errors: list[str] = []
    try:
        root = ET.parse(path).getroot()
    except (OSError, ET.ParseError) as exc:
        return {}, [f"{path}: {exc}"]
    if root.tag != "resources":
        return {}, [f"{path}: root element must be <resources>"]
    values: dict[str, str] = {}
    for item in root:
        if item.tag != tag:
            errors.append(f"{path}: unexpected resource element <{item.tag}>")
            continue
        name = item.attrib.get("name", "")
        value = (item.text or "").strip()
        if not name:
            errors.append(f"{path}: resource is missing its name")
        elif name in values:
            errors.append(f"{path}: duplicate resource name {name}")
        else:
            values[name] = value
    return values, errors


def validate(resource_root: Path = DEFAULT_RESOURCE_ROOT,
             tokens_path: Path = DEFAULT_TOKENS) -> list[str]:
    errors: list[str] = []
    try:
        tokens = json.loads(tokens_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return [f"{tokens_path}: {exc}"]

    colors, color_errors = _read_resources(resource_root / "values/colors.xml", "color")
    strings, string_errors = _read_resources(resource_root / "values/strings.xml", "string")
    errors.extend(color_errors)
    errors.extend(string_errors)

    if set(colors) != set(COLOR_MAP):
        errors.append("Android color resource names do not match the reviewed SUPY color allowlist")
    palette = tokens.get("palette", {})
    for resource_name, (section, token_name) in COLOR_MAP.items():
        expected = tokens.get(section, {}).get(token_name)
        if expected is None:
            errors.append(f"missing brand token: {section}.{token_name}")
        elif colors.get(resource_name) != expected:
            errors.append(f"{resource_name} must match {section}.{token_name} ({expected})")

    if strings != REQUIRED_STRINGS:
        errors.append("Android brand strings do not match the reviewed SUPY string allowlist")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--resource-root", type=Path, default=DEFAULT_RESOURCE_ROOT)
    parser.add_argument("--tokens", type=Path, default=DEFAULT_TOKENS)
    args = parser.parse_args()
    errors = validate(args.resource_root, args.tokens)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("SUPY Android branding resources match the versioned brand tokens.")
    print("Note: resource compilation and AOSP integration remain unverified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
