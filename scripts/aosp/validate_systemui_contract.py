#!/usr/bin/env python3
"""Validate SUPY's machine-readable SystemUI/Launcher integration contract.

This checks repository policy data only. It does not compile or validate AOSP.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTRACT = ROOT / "config/platform/systemui-integration-contract.v1.json"

REQUIRED_SURFACES = {
    "status_bar", "notification_shade", "quick_settings",
    "privacy_indicators", "keyguard", "recents", "home",
    "app_icons", "settings",
}
REQUIRED_TRUE_SECURITY = {
    "preserve_verified_boot", "preserve_selinux_enforcement",
    "preserve_platform_permission_checks", "preserve_keyguard_credential_flow",
    "preserve_privacy_indicators", "preserve_notification_lock_screen_redaction",
    "preserve_user_and_work_profile_isolation",
}
REQUIRED_FALSE_SECURITY = {
    "allow_ui_to_self_grant_privileges",
    "allow_spoofed_system_security_surfaces",
}
REQUIRED_EVIDENCE = {
    "aosp_build_logs", "system_image_hashes",
    "emulator_or_device_boot_evidence", "systemui_regression_results",
    "launcher_package_profile_icon_regression_results", "security_review",
}


def validate(data: dict) -> list[str]:
    errors: list[str] = []
    if data.get("version") != "1.0.0":
        errors.append("version must be 1.0.0")
    if data.get("status") != "engineering-contract":
        errors.append("status must remain engineering-contract until platform implementation")
    if set(data.get("scope", [])) != {"phone", "tablet"}:
        errors.append("scope must cover phone and tablet")

    surfaces = data.get("surfaces", [])
    ids = [item.get("id") for item in surfaces]
    if len(ids) != len(set(ids)):
        errors.append("surface IDs must be unique")
    missing = REQUIRED_SURFACES - set(ids)
    if missing:
        errors.append("missing required surfaces: " + ", ".join(sorted(missing)))
    for item in surfaces:
        if item.get("id") in {"status_bar", "notification_shade", "quick_settings", "privacy_indicators", "keyguard", "settings"} and item.get("trusted") is not True:
            errors.append(f"{item.get('id')} must remain a trusted platform surface")

    icons = data.get("launcher_icon_policy", {})
    for key in ("resolve_installed_apps_from_platform", "preserve_adaptive_icon_layers", "preserve_work_profile_badges", "fallback_to_original_icon_when_themed_asset_missing"):
        if icons.get(key) is not True:
            errors.append(f"launcher icon policy {key} must be true")
    for key in ("hardcode_app_catalog", "replace_all_app_icons_with_supy_brand"):
        if icons.get(key) is not False:
            errors.append(f"launcher icon policy {key} must be false")

    security = data.get("security_invariants", {})
    for key in REQUIRED_TRUE_SECURITY:
        if security.get(key) is not True:
            errors.append(f"security invariant {key} must be true")
    for key in REQUIRED_FALSE_SECURITY:
        if security.get(key) is not False:
            errors.append(f"security invariant {key} must be false")

    if not REQUIRED_EVIDENCE.issubset(set(data.get("evidence_required_before_claiming_implementation", []))):
        errors.append("implementation evidence list is incomplete")
    if not data.get("implementation_gates"):
        errors.append("implementation gates must not be empty")
    if not data.get("explicitly_not_implemented"):
        errors.append("current non-implementation disclosures must not be empty")
    return errors


def main() -> int:
    try:
        data = json.loads(CONTRACT.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read SystemUI contract: {exc}")
        return 1
    errors = validate(data)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("SUPY SystemUI/Launcher integration contract: valid (repository policy only)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
