#!/usr/bin/env python3
"""Read-only inventory of native SystemUI in an already-synced AOSP checkout.

SystemUI is part of the frameworks/base repository project. This tool records
that repository's exact resolved revision and inspects the nested SystemUI
module without modifying or building AOSP.
"""
from __future__ import annotations

import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

PROJECT_PATH = "frameworks/base"
SYSTEMUI_PATH = "packages/SystemUI"

# Broad discovery hints, not assertions about AOSP's directory layout.
DISCOVERY_TERMS = {
    "status_bar": ("statusbar", "status_bar"),
    "notifications": ("notification", "notifications"),
    "quick_settings": ("quicksettings", "quick_settings", "qs"),
    "keyguard": ("keyguard", "lockscreen", "lock_screen"),
    "privacy": ("privacy", "sensors"),
}
MAX_EXAMPLES_PER_AREA = 30


def discover_source_areas(systemui: Path) -> dict:
    found = {name: [] for name in DISCOVERY_TERMS}
    counts = {name: 0 for name in DISCOVERY_TERMS}
    source_files = sorted(
        path for path in systemui.rglob("*")
        if path.is_file() and path.suffix.lower() in {".kt", ".java", ".xml"}
    )
    for path in source_files:
        relative = str(path.relative_to(systemui)).lower()
        for area, terms in DISCOVERY_TERMS.items():
            if any(term in relative for term in terms):
                counts[area] += 1
                if len(found[area]) < MAX_EXAMPLES_PER_AREA:
                    found[area].append(str(path.relative_to(systemui)))
    return {
        area: {
            "matching_file_count": counts[area],
            "examples": found[area],
            "examples_truncated": counts[area] > MAX_EXAMPLES_PER_AREA,
        }
        for area in DISCOVERY_TERMS
    }


def inspect(root: Path) -> tuple[dict | None, list[str]]:
    errors: list[str] = []
    root = root.resolve()
    manifest_lock = root / "supy-aosp-manifest-lock.xml"
    project = root / PROJECT_PATH
    systemui = project / SYSTEMUI_PATH
    build_file = systemui / "Android.bp"
    app_manifest = systemui / "AndroidManifest.xml"

    if not (root / ".repo").is_dir():
        errors.append("AOSP repo metadata directory (.repo) is missing")
    if not manifest_lock.is_file():
        errors.append("resolved supy-aosp-manifest-lock.xml is missing; run the guarded source sync first")
    if not project.is_dir():
        errors.append(f"frameworks/base source directory is missing: {PROJECT_PATH}")
    if not systemui.is_dir():
        errors.append(f"native SystemUI source directory is missing: {PROJECT_PATH}/{SYSTEMUI_PATH}")
    if not build_file.is_file():
        errors.append("SystemUI Android.bp is missing; source layout must be reviewed")
    if not app_manifest.is_file():
        errors.append("SystemUI AndroidManifest.xml is missing")

    revision = None
    remote = None
    if manifest_lock.is_file():
        try:
            tree = ET.parse(manifest_lock)
            matches = [
                node for node in tree.getroot().iter("project")
                if node.get("path") == PROJECT_PATH
            ]
            if len(matches) != 1:
                errors.append("resolved manifest must contain exactly one frameworks/base project entry")
            else:
                revision = matches[0].get("revision")
                remote = matches[0].get("name")
                if not revision:
                    errors.append("frameworks/base manifest entry has no resolved revision")
        except ET.ParseError as exc:
            errors.append(f"resolved manifest lock is invalid XML: {exc}")

    package_name = None
    if app_manifest.is_file():
        try:
            package_name = ET.parse(app_manifest).getroot().get("package")
            if not package_name:
                errors.append("SystemUI AndroidManifest.xml has no package attribute")
        except ET.ParseError as exc:
            errors.append(f"SystemUI AndroidManifest.xml is invalid: {exc}")

    if errors:
        return None, errors

    source_areas = sorted(
        str(path.relative_to(systemui))
        for path in systemui.iterdir()
        if path.is_dir()
    )
    discovered_areas = discover_source_areas(systemui)
    result = {
        "aosp_root": str(root),
        "manifest_project_path": PROJECT_PATH,
        "systemui_module_path": f"{PROJECT_PATH}/{SYSTEMUI_PATH}",
        "manifest_project": remote,
        "resolved_revision": revision,
        "android_package": package_name,
        "build_definition": str(build_file.relative_to(root)),
        "manifest": str(app_manifest.relative_to(root)),
        "top_level_source_areas": source_areas,
        "discovered_platform_areas": discovered_areas,
        "read_only": True,
        "build_performed": False,
        "patches_applied": False,
    }
    return result, []


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--aosp-root", required=True, type=Path, help="root of the synced AOSP checkout")
    args = parser.parse_args()
    result, errors = inspect(args.aosp_root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, sort_keys=True))
    print("Inventory only: no AOSP files changed and no build was run.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
