#!/usr/bin/env python3
"""Validate SUPY OEM product configuration JSON files against the shared schema."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SCHEMA = ROOT / "config/oem/oem-config.schema.json"
DEFAULT_EXAMPLES = ROOT / "config/oem/examples"


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def validate_config(schema_path: Path, config_path: Path) -> list[str]:
    schema = load_json(schema_path)
    config = load_json(config_path)
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(config), key=lambda error: list(error.path))
    return [
        f"{config_path}: /{'/'.join(str(part) for part in error.path)}: {error.message}"
        for error in errors
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA)
    parser.add_argument(
        "--config",
        type=Path,
        action="append",
        help="Configuration file to validate. May be repeated; defaults to all example JSON files.",
    )
    args = parser.parse_args()

    config_paths = args.config or sorted(DEFAULT_EXAMPLES.glob("*.json"))
    if not config_paths:
        print("No OEM configuration JSON files were found.", file=sys.stderr)
        return 2

    try:
        schema = load_json(args.schema)
        Draft202012Validator.check_schema(schema)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"Invalid schema: {exc}", file=sys.stderr)
        return 2

    all_errors: list[str] = []
    for config_path in config_paths:
        try:
            all_errors.extend(validate_config(args.schema, config_path))
        except (OSError, json.JSONDecodeError, ValueError) as exc:
            all_errors.append(f"{config_path}: unable to read or validate JSON: {exc}")

    if all_errors:
        print("\n".join(all_errors), file=sys.stderr)
        return 1

    print(f"Validated {len(config_paths)} SUPY OEM configuration file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
