# SUPY Device Qualification Process

- Status: Proposed process
- Applies to: Every exact phone/tablet model and hardware revision

## Qualification states

1. RESEARCH_ONLY — public documentation reviewed; no SUPY hardware compatibility claim.
2. INTEGRATION — device-specific bring-up is in progress; incomplete functionality expected.
3. ENGINEERING_SUPPORTED — repeatable engineering build and defined core hardware test suite pass; not a consumer release claim.
4. SUPY_CERTIFIED — all applicable G0–G8 gates pass and an authorized SUPY reviewer approves the evidence.
5. OEM_PRODUCTION — SUPY_CERTIFIED plus OEM manufacturing, signing, support, legal, and release obligations are approved.

A device may be moved backwards if vendor support is withdrawn, a critical regression appears, or security maintenance becomes unavailable.

## Gate evidence

| Gate | Required evidence | Blocking conditions |
|---|---|---|
| G0 Rights | Source/binary/license inventory and redistribution approval | Missing rights or unclear provenance |
| G1 Buildability | Pinned manifest, reproducible build log, artifact hash | Non-repeatable build or missing vendor inputs |
| G2 Boot/recovery | Boot log, AVB state, recovery and restore test | Unrecoverable device or insecure boot configuration |
| G3 Hardware | Subsystem test records for all applicable functions | Critical hardware path fails |
| G4 Compatibility | Relevant Android compatibility and application test evidence | Applicable compatibility requirements unmet |
| G5 Security | Threat review, SELinux, permissions, encryption, patch and signing review | Critical/high unresolved security issue |
| G6 Performance | Measured startup, memory, thermal, battery and sustained-load results | Budgets not met or no measurements |
| G7 OTA | Signed update, interrupted update, recovery and rollback tests | Update integrity or recovery failure |
| G8 Product readiness | Localization, accessibility, notices, support and release docs | Missing legal notices or support owner |

## Test record minimum fields

- Test ID and date/time.
- Exact device model, revision, serial-safe test identifier (never publish personal device serials).
- SUPY build ID, source manifest revision, artifact hash.
- Test environment and tools.
- Preconditions and steps at a safe functional level.
- Expected and observed result.
- PASS / FAIL / BLOCKED / NOT_APPLICABLE.
- Logs and evidence location with access controls.
- Tester and reviewer.
- Linked issue for every failure.

## Release decision

A release board reviews:
- Gate completion and unresolved issue severity.
- Known limitations and customer disclosure.
- Security patch level and vendor support status.
- OTA ownership, signing-key custody, and rollback/recovery plan.
- License notices, SBOM, privacy disclosures, and OEM support obligations.

No certification is implied by a successful build, boot animation, emulator screenshot, or single subsystem test.
