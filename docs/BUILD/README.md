# SUPY OS Build Foundation

This directory defines the controlled path from SUPY's product architecture to a reproducible AOSP-based engineering build.

## Documents

- AOSP_BUILD_HOST_REQUIREMENTS.md: minimum documented environment and recommended project operating profile.
- AOSP_BASELINE_SELECTION.md: release-selection gates; no production baseline is approved yet.
- REPRODUCIBLE_BUILD_PLAN.md: staged source, configuration, build, artifact, and verification workflow.

## Current boundary

These documents are engineering plans, not evidence of a completed Android build. SUPY has not yet synced AOSP, produced a system image, booted a device, or passed device qualification.

The first build target may be a supported virtual AOSP target for build-pipeline validation. It must not be presented as proof of phone/tablet compatibility.