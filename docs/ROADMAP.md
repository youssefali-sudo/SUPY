# SUPY Roadmap

The roadmap is gate-based, not date-based. A phase advances only when its exit criteria have evidence.

## Phase 0 — Project foundation

Deliverables:
- Project charter and approved decisions.
- Architecture overview and threat model.
- Repository conventions and contribution workflow.
- Initial requirements and risk register.
- First target-device selection criteria.

Exit gate:
- Founder review completed.
- Open architecture decisions are listed with owners and evidence needed.
- No unrecorded assumptions about hardware or cloud dependencies.

## Phase 1 — Feasibility and reference platform

Deliverables:
- Selected reference device and exact hardware revision.
- Verified access to the required BSP, kernel, drivers, and firmware.
- AOSP baseline selection with support and security-update rationale.
- Build environment and reproducible build procedure.
- License and source provenance inventory.

Exit gate:
- A clean, repeatable build.
- Successful boot on the reference device.
- Critical hardware functions tested and recorded.
- Known limitations documented.

## Phase 2 — SUPY OS foundation

Deliverables:
- System UI design system and accessibility rules.
- Core navigation, home, lock screen, quick settings, notifications, and settings.
- App lifecycle and multitasking behavior.
- Update client and recovery behavior.
- Performance baselines and device-tier budgets.

Exit gate:
- Critical flows pass on physical hardware.
- Performance and battery measurements meet agreed device-specific targets.
- No unresolved critical security findings.

## Phase 3 — SUPY CLOUD foundation

Deliverables:
- Identity and device enrollment.
- Tenant model and authorization.
- Sync and storage prototypes.
- Backup and restoration.
- Device administration and update orchestration.

Exit gate:
- Tenant-isolation tests pass.
- Threat-model mitigations are implemented and reviewed.
- Backup restoration is demonstrated.
- Cloud outage does not break essential offline device functions.

## Phase 4 — SUPY BRAIN and first-party apps

Deliverables:
- Local inference feasibility benchmark.
- Permissioned capability broker.
- Voice interaction and interruption behavior.
- Initial productivity and system applications.

Exit gate:
- AI cannot bypass system authorization.
- Offline behavior is demonstrated on the selected hardware.
- Resource use, latency, privacy, and failure modes are documented.

## Phase 5 — OEM readiness

Deliverables:
- OEM configuration schema and validation.
- SUPY Original and White Label build profiles.
- Per-customer signing and release process.
- Compatibility test suite.
- Software bill of materials and third-party notices.
- Support, update, and vulnerability-response commitments.

Exit gate:
- A partner-style build is reproducible.
- Branding changes do not alter security controls.
- Release provenance and update ownership are clear.
- A full qualification report exists.

## Phase 6 — Commercial pilot

Deliverables:
- Demonstration package.
- Technical integration guide.
- Licensing and support proposal reviewed by qualified counsel.
- Pilot acceptance plan.
- Customer feedback and remediation process.

Exit gate:
- A real pilot partner and target device are identified.
- All contractual, security, support, and delivery obligations are understood.

## Release rule

A milestone is not complete because a screen looks correct or a build command exits successfully. Completion requires test evidence, documentation, known-issue disclosure, and review.
