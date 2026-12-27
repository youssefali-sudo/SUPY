#!/usr/bin/env python3
"""Read-only inventory of Launcher3 in an already-synced AOSP checkout.

This does not patch, build, or modify AOSP. It refuses to infer a source revision
when the resolved repo manifest lock is missing or does not name Launcher3.
"""
from __future__ import annotations

import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

PROJECT_PATH = "packages/apps/Launcher3"


def inspect(root: Path) -> tuple[dict | None, list[str]]:
    errors: list[str] = []
    root = root.resolve()
    manifest_lock = root / "supy-aosp-manifest-lock.xml"
    project = root / PROJECT_PATH
    build_file = project / "Android.bp"
    app_manifest = project / "AndroidManifest.xml"

    if not (root / ".repo").is_dir():
        errors.append("AOSP repo metadata directory (.repo) is missing")
    if not manifest_lock.is_file():
        errors.append("resolved supy-aosp-manifest-lock.xml is missing; run the guarded source sync first")
    if not project.is_dir():
        errors.append(f"Launcher3 source directory is missing: {PROJECT_PATH}")
    if not build_file.is_file():
        errors.append("Launcher3 Android.bp is missing; source layout must be reviewed")
    if not app_manifest.is_file():
        errors.append("Launcher3 AndroidManifest.xml is missing")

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
                errors.append("resolved manifest must contain exactly one Launcher3 project entry")
            else:
                revision = matches[0].get("revision")
                remote = matches[0].get("name")
                if not revision:
                    errors.append("Launcher3 manifest entry has no resolved revision")
        except ET.ParseError as exc:
            errors.append(f"resolved manifest lock is invalid XML: {exc}")

    package_name = None
    if app_manifest.is_file():
        try:
            package_name = ET.parse(app_manifest).getroot().get("package")
            if not package_name:
                errors.append("Launcher3 manifest has no package attribute")
        except ET.ParseError as exc:
            errors.append(f"Launcher3 AndroidManifest.xml is invalid: {exc}")

    if errors:
        return None, errors

    resource_dirs = sorted(
        str(path.relative_to(project))
        for path in project.iterdir()
        if path.is_dir() and path.name in {"res", "tests", "tests_apps", "quickstep"}
    )
    result = {
        "aosp_root": str(root),
        "project_path": PROJECT_PATH,
        "manifest_project": remote,
        "resolved_revision": revision,
        "android_package": package_name,
        "build_definition": str(build_file.relative_to(root)),
        "manifest": str(app_manifest.relative_to(root)),
        "top_level_source_areas": resource_dirs,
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
