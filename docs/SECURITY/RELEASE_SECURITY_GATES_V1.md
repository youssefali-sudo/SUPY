# SUPY OS Release Security Gates v1

**Status:** Required release checklist; no gate is currently certified as passed.

A release candidate must not be promoted unless every applicable gate has an evidence link, owner, reviewer, and recorded result. A “not applicable” result requires a written rationale.

## Gate A — Source and build integrity
- [ ] Exact AOSP manifest, SUPY commit, dependency revisions, and build environment recorded.
- [ ] Build provenance and artifact SHA-256 hashes recorded.
- [ ] Dependency and source scans reviewed; known critical/high findings resolved or formally risk-accepted.
- [ ] SBOM generated and retained.
- [ ] No secrets, private keys, debug tokens, or production credentials in repository or artifacts.
- [ ] Build is reproducible to the extent supported by the selected toolchain; deviations documented.

## Gate B — Boot and device integrity
- [ ] Production boot chain and verified-boot state validated on the exact device model/revision.
- [ ] Production bootloader state and rollback protection verified.
- [ ] Recovery and restore path tested.
- [ ] SELinux enforcing verified; no unexplained permissive domains.
- [ ] Debug interfaces and engineering credentials absent from production configuration.

## Gate C — Platform and app security
- [ ] Relevant CTS/VTS and platform test suites pass for the selected baseline/device.
- [ ] SUPY privileged components have documented permissions and SELinux policy review.
- [ ] Exported components, Binder APIs, deep links, and IPC authorization receive negative tests.
- [ ] TLS validation and cleartext-denial behavior tested.
- [ ] File-based encryption and Keystore behavior validated on hardware.
- [ ] Permission, lock-screen, and privacy behavior reviewed on phone and tablet form factors.

## Gate D — OTA and recovery
- [ ] OTA metadata and packages are cryptographically verified.
- [ ] Invalid signature, corrupted package, downgrade/rollback, interrupted update, and recovery scenarios tested.
- [ ] Production signing key custody, access log, backup/recovery, and rotation plan reviewed.
- [ ] Staged rollout, pause, rollback, and incident communication process documented.

## Gate E — Privacy and operations
- [ ] Data inventory, purpose, retention, deletion, and access controls reviewed.
- [ ] Telemetry and diagnostics are minimized and documented.
- [ ] Security contact and vulnerability intake process are operational.
- [ ] Incident-response owner and escalation path assigned.
- [ ] Supported device and security patch window are published only where contractually supportable.

## Gate F — Final approval
- [ ] Independent security review completed for release scope.
- [ ] Open findings and accepted risks approved by accountable release owner.
- [ ] Release notes identify fixed issues and known limitations.
- [ ] Release artifact hashes and signing identity published through trusted channels.

## Stop-ship conditions
Any failed signature/integrity check, known actively exploitable critical issue, exposed production secret, unexplained privilege escalation, failed recovery path, or inability to verify release provenance blocks promotion. A schedule or marketing deadline does not override a stop-ship condition.
