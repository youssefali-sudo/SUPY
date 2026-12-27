# Launcher3 AOSP Source Inventory

This is the next handoff between SUPY's reviewed Launcher3 contract and real AOSP source work.

## Purpose

Before changing Launcher3, capture the exact source revision and inspect the package layout from the resolved AOSP manifest. The inventory script is read-only: it does not patch files, create build definitions, compile Android resources, run Soong, or produce an image.

## Prerequisites

- A successfully synced AOSP checkout created by `scripts/aosp/sync-source.sh`.
- The checkout contains `.repo/` and the generated `supy-aosp-manifest-lock.xml`.
- The resolved manifest has exactly one project at `packages/apps/Launcher3`.

## Run

From the SUPY repository after placing the script in the checkout's SUPY tooling environment:

```bash
python3 scripts/aosp/inspect_launcher3_source.py --aosp-root /path/to/aosp
```

The JSON report records the Launcher3 manifest project name, resolved revision, Android package name, build definition, manifest, and selected top-level source areas.

## Fail-closed behavior

The tool exits non-zero if the checkout metadata, resolved manifest lock, Launcher3 project, Android.bp, or AndroidManifest.xml is missing or ambiguous. It does not guess a revision from a branch name or from the current date.

## What happens after inventory

1. Review the exact branch's Launcher3 build graph, source modules, resources, tests, and overlayable declarations.
2. Compare those facts with `config/platform/launcher3-integration-contract.v1.json`.
3. Propose a small, reviewable source patch only after the inventory is complete.
4. Build and boot an unmodified AOSP baseline before attributing failures or behavior to SUPY changes.

## Current limitation

No AOSP checkout is available in the tablet-only workflow yet. CI tests use temporary fixture directories to verify the inspector's fail-closed behavior; they are not a substitute for inspecting real AOSP source.
