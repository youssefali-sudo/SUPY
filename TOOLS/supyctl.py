#!/usr/bin/env python3
"""Read-only SUPY repository inspection CLI (no install or execution commands)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from OS.apps.manager_service import build_manager_snapshot  # noqa: E402
from OS.apps.registry import AppManifestError, load_manifest  # noqa: E402
from OS.settings.catalog import SettingsCatalogError, load_catalog  # noqa: E402


def app_dirs(root: Path) -> list[Path]:
    return sorted(p.parent for p in (root / "APPS").glob("*/manifest.json"))


def main() -> int:
    parser = argparse.ArgumentParser(prog="supyctl", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("apps", help="list valid app manifests")
    validate = sub.add_parser("validate-apps", help="validate all app manifests")
    validate.add_argument("--root", type=Path, default=ROOT)
    manager = sub.add_parser("app-manager", help="show the read-only app inventory")
    manager.add_argument("--root", type=Path, default=ROOT)
    settings = sub.add_parser("settings", help="list the read-only settings catalog")
    settings.add_argument("--category", help="filter by category id")
    settings.add_argument("--root", type=Path, default=ROOT)
    validate_settings = sub.add_parser("validate-settings", help="validate the settings catalog")
    validate_settings.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    root = getattr(args, "root", ROOT).resolve()

    if args.command == "app-manager":
        try:
            snapshot = build_manager_snapshot(root / "APPS")
        except (OSError, ValueError) as exc:
            print(f"APP INVENTORY ERROR: {exc}", file=sys.stderr)
            return 1
        for item in snapshot["source_apps"]:
            names = item["name"]
            label = names.get("en", item["title"]) if isinstance(names, dict) else item["title"]
            print(f"{item['status']}\t{item['app_id']}\t{label}\t{item['version'] or '-'}")
            if item["reason"] and item["status"] == "blocked":
                print(f"  reason: {item['reason']}")
            if item["declared_permissions"]:
                print(f"  declared permissions: {', '.join(item['declared_permissions'])}")
        summary = snapshot["summary"]
        print(
            f"Source apps: {summary['source_total']} | "
            f"installed apps: {summary['installed_total']} | "
            f"blocked source entries: {summary['source_blocked']}"
        )
        print("Installed inventory: unavailable (no authenticated platform bridge).")
        print("Read-only: install, launch, update, uninstall and permission enforcement are unavailable.")
        return 1 if summary["source_blocked"] else 0

    if args.command in {"settings", "validate-settings"}:
        try:
            catalog = load_catalog(root / "config/settings/settings-catalog.v1.json")
        except (SettingsCatalogError, OSError) as exc:
            print(f"INVALID SETTINGS CATALOG: {exc}", file=sys.stderr)
            return 1
        if args.command == "validate-settings":
            count = sum(len(category["items"]) for category in catalog["categories"])
            print(f"Validated {len(catalog['categories'])} settings categories and {count} entries.")
            return 0
        categories = [c for c in catalog["categories"] if not args.category or c["id"] == args.category]
        if args.category and not categories:
            print(f"Unknown settings category: {args.category}", file=sys.stderr)
            return 2
        for category in categories:
            print(f"[{category['id']}] {category['title']} / {category['titleEn']}")
            for item in category["items"]:
                print(f"  {item['id']}\t{item['title']}\t{item['owner']}\t{item['operation']}")
        print("Catalog only: no device setting was changed.")
        return 0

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
