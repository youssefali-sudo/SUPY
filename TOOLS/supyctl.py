#!/usr/bin/env python3
"""Small, safe SUPY repository inspection CLI (no install or execution commands)."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from OS.apps.registry import AppManifestError, load_manifest  # noqa: E402


def app_dirs(root: Path) -> list[Path]:
    return sorted(p.parent for p in (root / "APPS").glob("*/manifest.json"))


def main() -> int:
    parser = argparse.ArgumentParser(prog="supyctl", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("apps", help="list valid app manifests")
    validate = sub.add_parser("validate-apps", help="validate all app manifests")
    validate.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    root = getattr(args, "root", ROOT).resolve()
    dirs = app_dirs(root)
    if not dirs:
        print("No application manifests found.", file=sys.stderr)
        return 2
    failures = 0
    for app_dir in dirs:
        try:
            manifest = load_manifest(app_dir / "manifest.json", app_dir)
            print(f"{manifest['id']}\t{manifest['version']}\t{manifest['name']['en']} / {manifest['name']['ar']}")
        except (AppManifestError, OSError) as exc:
            failures += 1
            print(f"INVALID\t{app_dir}: {exc}", file=sys.stderr)
    if failures:
        print(f"{failures} invalid application manifest(s).", file=sys.stderr)
        return 1
    print(f"Validated {len(dirs)} application manifest(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
