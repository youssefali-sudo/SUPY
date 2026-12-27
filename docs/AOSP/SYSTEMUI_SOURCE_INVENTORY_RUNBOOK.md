# Native SystemUI AOSP Source Inventory

## Purpose

Inspect the native SystemUI module inside the AOSP `frameworks/base` repository before proposing platform changes. The inventory captures the exact resolved `frameworks/base` revision from the manifest lock and verifies the nested module's build definition and manifest.

This tool is read-only. It does not patch, build, compile resources, install, or boot Android.

## Prerequisites

- A successfully synced AOSP checkout created by `scripts/aosp/sync-source.sh`.
- The checkout contains `.repo/` and `supy-aosp-manifest-lock.xml`.
- The resolved manifest has exactly one project at `frameworks/base`.
- The nested module exists at `frameworks/base/packages/SystemUI`.

## Run

```bash
python3 scripts/aosp/inspect_systemui_source.py --aosp-root /path/to/aosp
```

The JSON report records the manifest project, exact revision, module package, build definition, manifest, and top-level source directories.

It also performs a bounded, read-only filename/path discovery pass for status-bar, notifications, Quick Settings, keyguard/lockscreen, and privacy-related source areas. Each category reports a match count and up to 30 example paths. These are discovery hints only: a match does not prove runtime ownership or behavior, and an empty category does not prove the feature is absent.

## Fail-closed behavior

The command exits non-zero when the checkout, manifest lock, frameworks/base project, SystemUI module, Android.bp, or AndroidManifest.xml is missing or ambiguous. It never substitutes a branch label for a resolved commit.

## Next engineering gate

After a real inventory is available:
1. Inspect SystemUI module dependencies and build targets at the pinned revision.
2. Locate status bar, notification shade, Quick Settings, privacy indicators, and lockscreen ownership in that exact source tree.
3. Map proposed SUPY changes to existing platform extension points and overlayable resources.
4. Keep permission, privacy, keyguard, and trusted system surfaces under platform ownership.
5. Build and boot an unmodified baseline before applying SUPY patches.

## Current limitation

No AOSP checkout has been synced in this tablet-only workflow. CI tests use temporary fixtures and validate the inspector logic only; they do not establish that the current AOSP source has been inspected or built.
