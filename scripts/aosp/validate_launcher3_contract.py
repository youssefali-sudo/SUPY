#!/usr/bin/env python3
"""Validate the machine-readable SUPY Launcher3 platform integration contract.

This validates engineering policy data only. It does not inspect or build AOSP.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTRACT = ROOT / "config/platform/launcher3-integration-contract.v1.json"

REQUIRED_OWNERSHIP = {
    "installed_app_inventory": "PackageManager and LauncherApps; never a bundled static list",
    "app_launch": "Platform activity resolution and permission enforcement",
    "widgets": "Android AppWidgetManager and host lifecycle",
    "shortcuts": "LauncherApps dynamic and pinned shortcut APIs",
    "profiles": "Android UserManager and managed-profile boundaries",
}
REQUIRED_SECURITY = (
    "launcher_cannot_grant_itself_permissions",
    "launch_through_platform_activity_manager",
    "honor_suspended_apps",
    "honor_user_restrictions",
    "preserve_profile_challenge",
    "no_notification_or_privacy_surface_spoofing",
    "no_cross_user_intent_or_data_shortcuts",
)
REQUIRED_EVIDENCE = (
    "source_commit_and_patch_set",
    "build_logs_and_image_hashes",
    "phone_and_tablet_boot_evidence",
    "package_icon_widget_and_shortcut_test_results",
    "rtl_ltr_and_accessibility_test_results",
    "multi_user_security_test_results",
    "startup_and_frame_performance_measurements",
)


def validate(data: dict) -> list[str]:
    errors: list[str] = []
    if data.get("version") != "1.0.0":
        errors.append("version must be 1.0.0")
    if data.get("status") != "engineering-contract":
        errors.append("status must remain engineering-contract")
    if set(data.get("scope", [])) != {"phone", "tablet"}:
        errors.append("scope must cover phone and tablet")

    ownership = data.get("ownership", {})
    for key, expected in REQUIRED_OWNERSHIP.items():
        if ownership.get(key) != expected:
            errors.append(f"ownership.{key} must remain platform-owned")

    identity = data.get("app_identity", {})
    for key in (
        "preserve_adaptive_icon_layers",
        "preserve_original_app_identity",
        "preserve_work_profile_badges",
        "preserve_suspended_and_disabled_state",
    ):
        if identity.get(key) is not True:
            errors.append(f"app_identity.{key} must be true")
    for key in ("static_or_fabricated_app_catalog", "blanket_supy_icon_replacement"):
        if identity.get(key) is not False:
            errors.append(f"app_identity.{key} must be false")

    workspace = data.get("workspace", {})
    for key in (
        "grid_must_adapt_to_window_size_classes",
        "support_folders",
        "support_app_shortcuts",
        "support_widgets",
        "support_drag_and_drop",
        "persist_layout_per_user",
        "prevent_cross_profile_data_leakage",
    ):
        if workspace.get(key) is not True:
            errors.append(f"workspace.{key} must be true")

    navigation = data.get("navigation", {})
    for key in (
        "rtl_and_ltr",
        "arabic_first",
        "keyboard_navigation",
        "screen_reader_semantics",
        "respect_font_scaling",
        "respect_display_size",
        "respect_edge_to_edge_and_insets",
        "avoid_fixed_pixel_assumptions",
    ):
        if navigation.get(key) is not True:
            errors.append(f"navigation.{key} must be true")

    search = data.get("search", {})
    if search.get("expose_private_work_content_without_authorization") is not False:
        errors.append("search must not expose private work content")
    if search.get("remote_search_default") is not False:
        errors.append("remote search must be opt-in, not default")

    security = data.get("security", {})
    for key in REQUIRED_SECURITY:
        if security.get(key) is not True:
            errors.append(f"security.{key} must be true")

    for key in REQUIRED_EVIDENCE:
        if key not in data.get("evidence_required", []):
            errors.append(f"missing evidence requirement: {key}")

    not_done = set(data.get("explicitly_not_implemented", []))
    for key in (
        "no_aosp_source_checkout",
        "no_launcher3_source_patch",
        "no_launcher_package_built",
        "no_system_image",
        "no_phone_or_tablet_boot_verification",
        "no_device_qualification",
    ):
        if key not in not_done:
            errors.append(f"must disclose current limitation: {key}")

    return errors


def main() -> int:
    try:
        data = json.loads(CONTRACT.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Unable to read Launcher3 contract: {exc}")
        return 2

    errors = validate(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    print("SUPY Launcher3 integration contract: valid")
    print("Policy validation only; no AOSP source integration or build is implied.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
